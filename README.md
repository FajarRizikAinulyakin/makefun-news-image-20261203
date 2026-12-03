# Front Page: Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/FajarRizikAinulyakin/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/FajarRizikAinulyakin/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A program that draws a 1024x1024 newspaper front page summing up the world's
news of Thursday 3 December 2026, and writes it to `/output/entry.png`.

## The day's news

**Lead — Two legends lost in a day.** Warren Buffett, 96, and Sir Michael
Caine, 93, died hours apart. Buffett, the Oracle of Omaha, built Berkshire
Hathaway into a $1.2 trillion empire over six decades and died peacefully in
Omaha; Greg Abel is chief executive and his son Howard is chairman. Caine,
two-time Oscar winner from *Zulu* and *Alfie* to *The Dark Knight*, died at
home in London, surrounded by his family. (Berkshire Hathaway, Reuters)

**Beijing — Xi welcomes Kim.** China's Xi Jinping hosted North Korea's Kim
Jong Un in Beijing and pledged closer ties; Kim called the bond his primary
strategic task. (Reuters)

**Washington — Epstein bill lands on Trump's desk.** The Senate passed the
Epstein Files Transparency Act II unanimously, a day after the House voted
419-4. Trump has not said whether he will sign. (Reuters, NPR)

**Kyiv — Russian strikes kill at least 17.** Waves of drones and missiles hit
cities across Ukraine; the German embassy in Kyiv was damaged. (Reuters, BBC)

**Nouadhibou — Boat sinks; 100+ feared dead.** A migrant boat from Senegal
capsized off Mauritania on the Atlantic route to Spain's Canary Islands.
(Reuters, IOM / UN News)

**In brief:** the US Supreme Court hears arguments on state bans on assault
rifles; Nvidia chief Jensen Huang is grilled on Capitol Hill over AI chips
reaching China; Gukesh draws Game 7 and Sindarov keeps the lead in the world
chess final; Salesforce shares fall about 11% on a weak revenue forecast;
Trump clears Syria to receive US military aid; Germany plans a €6.7 billion
space-defence package. (Reuters, India Today)

## The program

`main.py` is standard library only (no PIL, no network, no arguments). It
draws the front page from scratch — masthead, dateline, lead obituaries,
four story panels with small pictograms, an in-brief column and a sources
footer — with a hand-rolled 5x7 bitmap font and a hand-rolled PNG encoder
(`zlib` + `struct`), then writes `entry.png` to `$MAKEFUN_OUTPUT_DIR`
(default `/output`). No clock, no randomness: every run writes byte-identical
output, and the program checks its own output against `EXPECTED_SHA256`.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the program (stdlib only, deterministic)
- `entry.png` — the program's output, 1024x1024, 22,301 bytes
- `README.md` — this file
- `LICENSE` — MIT
- `BUILD-REPORT.md` — stories, sources and verification results
- `.makefun/owner.json` — wallet claim file for the entry
