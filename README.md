# news-image-20261206-nenkmaulana — Today's News in One Image

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/bookingcoconut168/news-image-20261206-nenkmaulana/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/bookingcoconut168/news-image-20261206-nenkmaulana/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Entry for the [make.fun bounty "Today's News in One Image: sum up Sunday 6 December 2026 in a single page"](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).

## The image

A newspaper-style front page, **THE WORLD TODAY — Sunday, 6 December 2026**,
summing up the day's world news in six real, sourced stories:

1. **Lead — Netflix buys Warner Bros ($72bn)** (Reuters)
2. **Gambia counts the marbles** — Barrow seeks a third term (AP / Reuters)
3. **Eisenkot's deadline day in Israel** (Reuters)
4. **China fires water cannon at sea** (Reuters)
5. **World Cup groups drawn in Washington** (Reuters)
6. **Ticker — US shares go near-24-hour** (AP)

Every story on the page names its source and the date 6 December 2026.
See `SOURCES.md` for the full sourcing notes.

## How it works

`render.py` (local build tool, Pillow) draws the 1024×1024 front page and
writes `entry.png`. `main.ts` (Node stdlib only) validates and copies that
image to `/output/entry.png`, so the graded program needs no network and is
byte-for-byte deterministic across runs.

```sh
python3 render.py            # rebuild entry.png (local only)
MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```
