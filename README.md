# world-news-3-december-2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/isnoop4/world-news-3-december-2026/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/isnoop4/world-news-3-december-2026/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of Thursday 3 December 2026: six pictured stories from five
regions and fields, each with a place tag and a two-line label, plus three more in an "also today" strip.

![The world's news in one day: Thursday 3 December 2026](entry.png)

## What it shows

| Story | As reported on 3 December 2026 |
|---|---|
| Kyiv | A Russian strike hit a shopping centre in Kyiv's Obolon district on Thursday morning; the mayor said four people were killed, later reports said at least five (Reuters, BBC). |
| Strait of Hormuz | Iran's Revolutionary Guards navy said an oil tanker exploded and caught fire after hitting a sea mine (Reuters). The label keeps it as their statement. |
| Washington | Nvidia's chief executive testified to the US Senate Banking Committee and was pressed over advanced AI chips reaching China (Reuters, CNN). |
| Climate | The UN weather agency said this El Niño is the strongest on record (UN News). Hong Kong reached 28.9°C, its hottest December day on record (AFP). |
| Space | NASA's Europa Clipper flew past Earth for a gravity assist on its way to Jupiter (AP, NASASpaceflight). |
| Paris | Denmark and France signed a declaration on nuclear deterrence cooperation (Élysée, Reuters). |
| Also today | Kim Jong Un's state visit to China ended (Reuters); Germany summoned Russia's ambassador (BBC, Reuters); South Korea's Supreme Court upheld former first lady Kim Keon Hee's five-year prison term (Reuters). |

## How it is made

- `poster.svg` is the poster: header with the date, six tiles, the strip. All lettering is real text.
- `art/` holds the six pictures used in the tiles. They have no lettering; they were generated for this
  entry as one sheet and cut with `tools/cut_panels.py`, which also corrects the Ukrainian flag.
- `tools/render.sh` renders `poster.svg` to `entry.png` (1024×1024 PNG) with headless Chromium.
- `main.ts` checks `entry.png` against the size limits and writes it to the output folder.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=zr9ef9xb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
