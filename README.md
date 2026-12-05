# The World on One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Heru1933/news-image-20261204-acct029/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Heru1933/news-image-20261204-acct029/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the [make.fun bounty **news-image-20261204**](https://make.fun/bounty/news-image-20261204):
"Sum up 4 December's world news in one image".

## What it is

A single 1024×1024 newspaper image (`entry.png`) covering 4 December 2026
in 42 stories:

- **15 drawn hero stories** — Kyiv strike, Bitcoin crash to $42,000,
  Papua riots (62 dead), US jobs (−6,000), RBI rate hike, Bolton
  sentencing, F-16 pilot rescue, Duterte trial, Kim's return, Gaza force,
  Yoon sentence cut, Hezbollah clashes, Woolworths cyberattack, Estonia
  warning, Bougainville vote — each with a drawn illustration and a
  CONFIRMED / OFFICIAL / REPORTED tag.
- **27 stories in brief** in "ALSO ON FRIDAY 4 DECEMBER".
- **FRIDAY IN NUMBERS** strip, a UTC timeline, a numbered world map
  (pins 1–15, dots 16–42) with real Natural Earth coastlines, a DATE CHECK
  bar and a sources footer.

All illustrations are drawn (no faces, victims, blood or real logos).

## How to run

```sh
python3 main.py
```

Copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (or a folder outside the
repo when that variable is unset) and exits 0. Standard library only,
no network, no fonts.
