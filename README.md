# world-news-3-december-2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/isnoop4/world-news-3-december-2026/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/isnoop4/world-news-3-december-2026/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of Thursday 3 December 2026 in 29 stories: twelve pictured tiles,
each with a number, a place tag, a source tag and a short headline, and seventeen one-line briefs. The footer
counts them by region: Europe 5, Americas 7, Asia 5, Middle East 3, Africa 2, science & markets 5, sport 2.

![The world's news in one day: Thursday 3 December 2026](entry.png)

## What it shows

| # | Story | As reported on 3 December 2026 |
|---|---|---|
| 1 | Kyiv | A Russian strike hit a shopping centre in Kyiv's Obolon district on Thursday morning; the mayor said four people were killed, later reports said at least five (Reuters, NBC News). |
| 2 | Strait of Hormuz | Iran's Revolutionary Guards said a tanker hit a sea mine (Reuters). The label keeps it as their statement. |
| 3 | Washington | Nvidia's chief executive testified to the US Senate Banking Committee and was pressed over advanced AI chips reaching China (Reuters). |
| 4 | El Niño | The UN warned on Thursday that the current El Niño is the strongest recorded (AFP). |
| 5 | India | The upper house of parliament approved on Thursday the expansion of the legislatures, the lower house to nearly 850 seats from 543 (Reuters). |
| 6 | Paris | Denmark's prime minister and France's president signed a declaration of intent on nuclear deterrence cooperation (Reuters, Élysée). |
| 7 | Ethiopia | Lawmakers approved constitutional changes on Thursday replacing the parliamentary system with a presidential one (Reuters). |
| 8 | Markets | Bitcoin fell to a two-year low on Thursday as the crypto market dropped below $2 trillion (Reuters). |
| 9 | Oceans | The sei whale moved from endangered to vulnerable in Thursday's IUCN Red List update: about 45,000 mature animals, up from about 15,000 in the mid-1970s (Reuters). |
| 10 | Space | NASA's Europa Clipper completed its Earth gravity assist on its way to Jupiter (NASA). |
| 11 | China | Kim Jong Un left Tianjin on Thursday, ending his first state visit to China (Reuters). |
| 12 | Chess | Game eight of the world championship in Geneva was drawn on Thursday; Javokhir Sindarov leads Gukesh Dommaraju 5–3 (Chess.com). |
| 13 | Mexico | President Claudia Sheinbaum said on Thursday that Mexican citizens are being recruited to fight in the Russia-Ukraine war (Reuters). |
| 14 | Saudi Arabia | Syria's defence ministry said several Syrian officers were killed in an accident during a military exercise in Saudi Arabia on Thursday (Reuters). |
| 15 | US jobs | Initial jobless claims fell to 181,000, the lowest since May 1969, the Labor Department said on Thursday (Reuters). |
| 16 | Seoul | South Korea's Supreme Court upheld former first lady Kim Keon Hee's five-year prison term on Thursday (AP). |
| 17 | Hong Kong | 28.9°C on Thursday, the hottest December day since records began in 1884 (AFP). |
| 18 | Venezuela | Recovery from the earthquake will cost about $21.95 billion, the UN said on Thursday (Reuters). |
| 19 | France | 2026 is the country's hottest year on record, Météo-France said on Thursday (Reuters). |
| 20 | Health | Johnson & Johnson said on Thursday its bladder cancer therapy met the main goal of a late-stage trial (Reuters). |
| 21 | Brazil | President Lula signed an executive order on Thursday for an airline aid package (Reuters). |
| 22 | Argentina | The government announced on Thursday sanctions proceedings against four more entities over a Falklands oil project (Reuters). |
| 23 | Indonesia | The rupiah fell to a fresh record low on Thursday (Reuters). |
| 24 | Canada | CIBC, TD and RBC reported higher fourth-quarter profit on Thursday (Reuters). |
| 25 | South Africa | President Ramaphosa said on Thursday the ball was in the Democratic Alliance's court over the coalition's future (Reuters). |
| 26 | Britain | The government said on Thursday it would ban ransom payments by hospitals, councils, schools and critical infrastructure operators (Reuters). |
| 27 | Russia | Moscow summoned the British and French ambassadors on Thursday over an alleged call transcript that London and Paris call fake (Reuters). |
| 28 | Turkey | A magnitude 5.5 earthquake struck Corum province, the disaster agency AFAD said on Thursday (Reuters). |
| 29 | Football | Brazil, Argentina, Italy and Spain reached the quarter-finals of the U-17 World Cup in Qatar (QNA). |

## How it is made

- `tools/make_poster.py` writes `poster.svg`: header with the date, twelve tiles, the briefs, the footer.
  All lettering is real text; the script measures every line and stops if one would not fit, or if the
  region counts would not add up to the stories drawn.
- `art/` holds the twelve pictures used in the tiles. They have no lettering; they were generated for
  this entry as two sheets of six in one style and cut with `tools/cut_panels.py`, which also corrects
  the Ukrainian flag.
- `tools/render.sh` renders `poster.svg` to `entry.png` (1024×1024 PNG) with headless Chromium.
- `main.ts` checks `entry.png` against the size limits and writes it to the output folder.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=zr9ef9xb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
