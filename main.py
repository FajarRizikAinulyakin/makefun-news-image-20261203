#!/usr/bin/env python3
"""Front Page: Thursday 3 December 2026.

Draws a 1024x1024 newspaper front page summing up the world's news of
Thursday 3 December 2026 and writes it to $MAKEFUN_OUTPUT_DIR/entry.png
(or /output/entry.png by default).

Standard library only. No network, no arguments, no randomness, no clock:
every run writes byte-identical output. The picture is drawn from scratch
with a hand-rolled 5x7 bitmap font and a hand-rolled PNG encoder.

Stories (all first reported late 2 Dec / early 3 Dec 2026 UTC, verified
against Reuters, BBC, NPR, IOM/UN News and Berkshire Hathaway):
  lead   - Warren Buffett, 96, and Sir Michael Caine, 93, die hours apart
  Beijing - Xi Jinping welcomes Kim Jong Un to Beijing
  Washington - Epstein Files Transparency Act II reaches Trump's desk
  Kyiv   - Russian strikes kill at least 17; German embassy damaged
  Nouadhibou - migrant boat sinks off Mauritania; 100+ feared dead
  In brief - Supreme Court assault-rifle arguments; Nvidia on the Hill;
             Gukesh draws Game 7; Salesforce slides; Syria aid; Germany
             plans a space-defence package.
"""

import hashlib
import os
import struct
import sys
import zlib

# Filled in after the first run: the SHA-256 of the PNG this program writes.
# The program refuses to finish if a later change alters the output.
EXPECTED_SHA256 = "3e9bd4054c5490f3212d81d97931cb251a00732d68d814a3f83d6ad51a4edf08"

WIDTH = 1024
HEIGHT = 1024

PAPER = (247, 243, 234)   # warm newsprint
INK = (22, 22, 22)        # near-black
RED = (166, 28, 24)       # headline red
GREY = (110, 105, 95)     # secondary rules
LIGHT = (232, 226, 212)   # panel fill
BLUE = (28, 58, 96)       # accent

# ---------------------------------------------------------------- font ----
# 5x7 bitmap font, '#' = ink. Only the characters the page uses.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "+": ("00000", "00100", "00100", "01110", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "*": ("00000", "10101", "01110", "10101", "00000", "00000", "00000"),
    "\u2014": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    "\u2022": ("00000", "00100", "01110", "01110", "01110", "00100", "00000"),
}


def text_width(text, scale):
    return len(text) * 6 * scale - scale


def wrap(text, max_width, scale):
    """Greedy word wrap; returns a list of lines that fit max_width px."""
    char_w = 6 * scale
    max_chars = max(1, max_width // char_w)
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split(" ")
        line = ""
        for word in words:
            trial = word if not line else line + " " + word
            if len(trial) <= max_chars:
                line = trial
            else:
                if line:
                    lines.append(line)
                # A single over-long word is hard-split.
                while len(word) > max_chars:
                    lines.append(word[:max_chars])
                    word = word[max_chars:]
                line = word
        if line:
            lines.append(line)
    return lines


# -------------------------------------------------------------- canvas ----
class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(color)

    def fill_rect(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        row = bytes(color) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.px[i:i + len(row)] = row

    def hline(self, x, y, w, color, thick=1):
        self.fill_rect(x, y, w, thick, color)

    def vline(self, x, y, h, color, thick=1):
        self.fill_rect(x, y, thick, h, color)

    def rect(self, x, y, w, h, color, thick=1):
        self.hline(x, y, w, color, thick)
        self.hline(x, y + h - thick, w, color, thick)
        self.vline(x, y, h, color, thick)
        self.vline(x + w - thick, y, h, color, thick)

    def line(self, x0, y0, x1, y1, color):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, color)
            if x0 == x1 and y0 == y1:
                return
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, color, fill=False):
        x = 0
        y = r
        d = 1 - r
        while x <= y:
            if fill:
                for xx in range(cx - x, cx + x + 1):
                    self.set(xx, cy + y, color)
                    self.set(xx, cy - y, color)
                for xx in range(cx - y, cx + y + 1):
                    self.set(xx, cy + x, color)
                    self.set(xx, cy - x, color)
            else:
                for px, py in ((cx + x, cy + y), (cx - x, cy + y),
                               (cx + x, cy - y), (cx - x, cy - y),
                               (cx + y, cy + x), (cx - y, cy + x),
                               (cx + y, cy - x), (cx - y, cy - x)):
                    self.set(px, py, color)
            x += 1
            if d < 0:
                d += 2 * x + 1
            else:
                y -= 1
                d += 2 * (x - y) + 1

    def star(self, cx, cy, r, color):
        # Five-pointed star, drawn as ten spokes.
        import math
        pts = []
        for k in range(10):
            ang = -math.pi / 2 + k * math.pi / 5
            rr = r if k % 2 == 0 else r * 0.42
            pts.append((cx + int(rr * math.cos(ang)),
                        cy + int(rr * math.sin(ang))))
        for k in range(10):
            self.line(pts[k][0], pts[k][1],
                      pts[(k + 1) % 10][0], pts[(k + 1) % 10][1], color)
        for k in range(5):
            self.line(cx, cy, pts[2 * k][0], pts[2 * k][1], color)

    def text(self, x, y, s, scale, color):
        s = s.upper()
        cx = x
        for ch in s:
            glyph = FONT.get(ch, FONT[" "])
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == "1":
                        self.fill_rect(cx + col * scale, y + row * scale,
                                       scale, scale, color)
            cx += 6 * scale
        return cx

    def text_center(self, y, s, scale, color, x0=0, x1=WIDTH):
        w = text_width(s, scale)
        self.text(x0 + (x1 - x0 - w) // 2, y, s, scale, color)

    def para(self, x, y, s, scale, color, max_width, leading=None):
        if leading is None:
            leading = 7 * scale + 4
        for line in wrap(s, max_width, scale):
            self.text(x, y, line, scale, color)
            y += leading
        return y


# ------------------------------------------------------------ drawing ----
def draw_masthead(cv):
    cv.hline(32, 22, 960, INK, 3)
    cv.text_center(38, "THE WORLD TODAY", 7, INK)
    cv.hline(32, 96, 960, INK, 2)
    cv.hline(32, 101, 960, INK, 1)
    cv.text(32, 112, "THURSDAY 3 DECEMBER 2026", 2, INK)
    right = "ONE DAY'S WORLD NEWS"
    cv.text(992 - text_width(right, 2), 112, right, 2, RED)
    cv.hline(32, 134, 960, INK, 2)


def draw_lead(cv):
    cv.text_center(150, "TWO LEGENDS LOST IN A DAY", 5, RED)
    cv.text_center(196, "BUFFETT, 96, AND CAINE, 93, DIE HOURS APART", 3, INK)
    # Two obituary panels.
    for x, initials, name, body in (
        (32, "WB", "WARREN BUFFETT, 96",
         "The Oracle of Omaha built Berkshire Hathaway into a $1.2 "
         "trillion empire over six decades. He died peacefully in Omaha. "
         "Greg Abel is chief executive; his son Howard is chairman."),
        (522, "MC", "SIR MICHAEL CAINE, 93",
         "Two-time Oscar winner whose career ran from Zulu and Alfie to "
         "The Dark Knight. He died at home in London, surrounded by his "
         "family, after eight decades on screen."),
    ):
        cv.rect(x, 232, 470, 196, INK, 2)
        cv.fill_rect(x + 2, 234, 466, 40, LIGHT)
        cv.circle(x + 34, 254, 16, RED, fill=True)
        cv.text_center(247, initials, 2, PAPER, x + 18, x + 50)
        cv.text(x + 56, 246, name, 3, INK)
        cv.para(x + 16, 292, body, 2, INK, 438)
    cv.hline(32, 444, 960, INK, 2)


def draw_icon(cv, kind, cx, cy):
    if kind == "star":
        cv.star(cx, cy, 15, RED)
    elif kind == "dome":
        cv.fill_rect(cx - 16, cy + 2, 32, 4, BLUE)
        cv.fill_rect(cx - 12, cy - 4, 24, 8, BLUE)
        cv.circle(cx, cy - 4, 9, BLUE, fill=True)
        cv.fill_rect(cx - 16, cy + 6, 32, 3, BLUE)
    elif kind == "burst":
        for k in range(8):
            import math
            ang = k * math.pi / 4
            cv.line(cx, cy,
                    cx + int(15 * math.cos(ang)),
                    cy + int(15 * math.sin(ang)), RED)
        cv.circle(cx, cy, 5, RED, fill=True)
    elif kind == "wave":
        for dy in (0, 8):
            for xx in range(cx - 16, cx + 17, 4):
                cv.set(xx, cy + dy + (1 if (xx // 4) % 2 else 0), BLUE)
                cv.set(xx + 1, cy + dy + (1 if (xx // 4) % 2 else 0), BLUE)
            cv.line(cx - 16, cy + dy + 2, cx + 16, cy + dy + 2, BLUE)


def draw_grid(cv):
    cv.text(32, 458, "AROUND THE WORLD", 2, RED)
    panels = [
        ("BEIJING", "XI WELCOMES KIM TO BEIJING",
         "China's Xi hosts North Korea's Kim Jong Un and pledges closer "
         "ties. Kim calls the bond his primary strategic task.", "star"),
        ("WASHINGTON", "EPSTEIN BILL LANDS ON TRUMP'S DESK",
         "Senate passes it unanimously, a day after the House voted "
         "419-4. Trump has not said whether he will sign.", "dome"),
        ("KYIV", "RUSSIAN STRIKES KILL AT LEAST 17",
         "Waves of drones and missiles hit cities across Ukraine. The "
         "German embassy in Kyiv is damaged.", "burst"),
        ("NOUADHIBOU", "BOAT SINKS; 100+ FEARED DEAD",
         "Migrant boat from Senegal capsizes off Mauritania on the "
         "Atlantic route to Spain's Canary Islands.", "wave"),
    ]
    for i, (kicker, head, body, icon) in enumerate(panels):
        x = 32 + (i % 2) * 490
        y = 484 + (i // 2) * 148
        cv.rect(x, y, 470, 136, INK, 2)
        cv.text(x + 14, y + 12, kicker, 2, RED)
        draw_icon(cv, icon, x + 440, y + 24)
        yy = cv.para(x + 14, y + 34, head, 3, INK, 400, leading=25)
        cv.para(x + 14, yy + 2, body, 2, INK, 442)
    cv.hline(32, 792, 960, INK, 2)


def draw_brief(cv):
    cv.text(32, 806, "IN BRIEF", 2, RED)
    items = [
        "US Supreme Court hears arguments on state bans on assault rifles.",
        "Nvidia chief Jensen Huang grilled on Capitol Hill over AI chips reaching China.",
        "Gukesh draws Game 7; Sindarov keeps the lead in the world chess final.",
        "Salesforce shares fall about 11% on a weak revenue forecast.",
        "Trump clears Syria to receive US military aid.",
        "Germany plans a 6.7 billion euro space-defence package.",
    ]
    for i, item in enumerate(items):
        x = 32 + (i % 2) * 490
        y = 834 + (i // 2) * 40
        cv.text(x, y, "\u2022", 2, RED)
        cv.para(x + 16, y, item, 2, INK, 450)
    cv.hline(32, 958, 960, INK, 2)
    cv.text_center(970, "SOURCES: BERKSHIRE HATHAWAY, REUTERS, BBC, NPR, IOM, UN NEWS", 2, GREY)
    cv.text_center(990, "ALL STORIES FIRST REPORTED 2-3 DECEMBER 2026. DRAWN BY A PROGRAM; NO PHOTOGRAPH USED.", 2, GREY)


def draw_page():
    cv = Canvas(WIDTH, HEIGHT, PAPER)
    draw_masthead(cv)
    draw_lead(cv)
    draw_grid(cv)
    draw_brief(cv)
    return cv


# -------------------------------------------------------------- PNG ------
def chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def encode_png(cv):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)  # filter: none
        raw += cv.px[y * stride:(y + 1) * stride]
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    return png


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    png = encode_png(draw_page())
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(png)
    digest = hashlib.sha256(png).hexdigest()
    print("wrote %s (%d bytes) sha256=%s" % (path, len(png), digest))
    if EXPECTED_SHA256:
        if digest != EXPECTED_SHA256:
            print("ERROR: output hash %s != EXPECTED_SHA256 %s"
                  % (digest, EXPECTED_SHA256), file=sys.stderr)
            return 1
        print("self-check OK: output matches EXPECTED_SHA256")
    else:
        print("note: EXPECTED_SHA256 is unset; record the hash above")
    return 0


if __name__ == "__main__":
    sys.exit(main())
