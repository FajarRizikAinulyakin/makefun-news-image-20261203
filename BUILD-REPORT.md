# Build report — news-image-20261203

Built 3 December 2026 (session started after the competition opened at
2026-12-03T00:00:00Z). Entry written from scratch in this session; no file
was copied from any previous news-image edition.

## Competition

- Slug: `news-image-20261203`
- Title: "Sum up 3 December's world news in one image"
- Page: https://make.fun/bounty/news-image-20261203
- Entry fee: free; pot $100 (1st $20, 50 places share)
- Deadline: 2026-12-05T00:00:00Z (5 Dec 2026 07:00 WIB)

## Stories chosen (all verified against real sources)

1. **Lead — Buffett and Caine die, aged 96 and 93.**
   Berkshire Hathaway announced Warren Buffett died peacefully in Omaha on
   1 Dec, aged 96; Sir Michael Caine's family announced he died at home in
   London on 1 Dec, aged 93. Both deaths were the dominant headlines of
   2 Dec, first reported late 2 Dec UTC / early 3 Dec in Asia.
   Sources: Berkshire Hathaway press release 1 Dec 2026; Reuters; NPR;
   family statement via Deadline/AFP.
2. **Beijing — Xi welcomes Kim Jong Un.**
   Xi hosted Kim in Beijing, pledging stronger economic and diplomatic ties;
   Kim called closer ties his "primary strategic task".
   Source: Reuters world news summary, 2 Dec 2026.
3. **Washington — Epstein Files Transparency Act II reaches Trump.**
   Senate passed it unanimously on 2 Dec, a day after the House voted 419-4;
   Trump has not said whether he will sign.
   Sources: Reuters, 2 Dec 2026; NPR, 2 Dec 2026.
4. **Kyiv — Russian strikes kill at least 17.**
   Waves of drones and missiles hit cities across Ukraine; the German embassy
   in Kyiv was damaged.
   Sources: Reuters, 2 Dec 2026; BBC, 3 Dec 2026.
5. **Nouadhibou — Migrant boat sinks; 100+ feared dead.**
   Boat from Senegal capsized off Mauritania on the Atlantic route to
   Spain's Canary Islands; IOM says more than 100 feared dead, toll still
   being verified (higher unreconciled local figures deliberately not used).
   Sources: IOM / UN News, 2 Dec 2026; Reuters, 2 Dec 2026.
6. **In brief** — US Supreme Court hears arguments on state assault-rifle
   bans (Reuters); Nvidia chief Jensen Huang grilled on Capitol Hill over AI
   chips reaching China (Reuters); Gukesh draws Game 7, Sindarov keeps the
   lead in the world chess final (India Today / The Hindu); Salesforce shares
   fall ~11% on a weak revenue forecast (Reuters); Trump clears Syria to
   receive US military aid (Reuters); Germany plans a €6.7bn space-defence
   package (Reuters).

## Files

| File | Size | SHA-256 |
| --- | --- | --- |
| `main.py` | 17,130 B | f5f0ae4810f7354e0d6f458dea87a03bb0148f59654ebb4832d01d2b27b19570 |
| `entry.png` | 22,301 B | 3e9bd4054c5490f3212d81d97931cb251a00732d68d814a3f83d6ad51a4edf08 |
| `README.md` | 3,092 B | — |
| `LICENSE` | 1,068 B | — |
| `BUILD-REPORT.md` | this file | — |
| `.makefun/owner.json` | 57 B | — |

## Verification (all passed)

- `python3 -m py_compile main.py` — clean.
- Imports: `hashlib, os, struct, sys, zlib` — stdlib only; no network, no
  arguments, no clock, no randomness.
- Ran `main.py` twice into two different output dirs: outputs byte-identical
  (`cmp` clean); both runs printed `self-check OK` against
  `EXPECTED_SHA256 = 3e9bd4054c5490f3212d81d97931cb251a00732d68d814a3f83d6ad51a4edf08`.
- PNG structure: valid 8-byte signature; chunks IHDR (13), IDAT (22,244),
  IEND (0); every chunk CRC valid; no bytes after IEND.
- IHDR: 1024x1024, bit depth 8, colour type 2 (RGB); all scanline filters 0.
- File size 22,301 bytes ≤ 1,048,576.
- ASCII downsample render (128x64) plus zoomed crops of the masthead, lead
  headline and obituary panels: masthead "THE WORLD TODAY", dateline
  "THURSDAY 3 DECEMBER 2026", headline "TWO LEGENDS LOST IN A DAY",
  subhead, both obituary panels, four story panels, six in-brief items and
  the sources footer are all in place and legible; nothing is cut off at
  the edges.
- `entry.png` in this directory is the exact output of `main.py`
  (same SHA-256 as the two verification runs).
