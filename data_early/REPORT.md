# Paper-trading scoreboard

Updated 2026-12-19 04:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $17.52 (-82.5%) = cash $14.96 + open coins $2.56 (started $100.00)
- Closed trades: 248 | wins 65 | open 1
- Profit: -$83.04 | average win +$3.97 | average loss -$1.86
- Profit without the single best trade: -$95.68
- How trades ended: stop loss 181, take profit 63, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SANTA | 12-19 02:40 | $2.00 | +28% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-18 05:30 | Zerocoin | -$1.15 | stop loss (-57%) |
| 12-18 06:35 | ANIME | -$0.98 | stop loss (-48%) |
| 12-18 15:50 | Milla | -$0.82 | stop loss (-40%) |
| 12-18 19:50 | OFF | -$1.04 | stop loss (-51%) |
| 12-18 20:25 | LYX | -$1.12 | stop loss (-55%) |
| 12-18 20:40 | BAWK | +$2.93 | take profit (+152%) |
| 12-18 21:00 | nima | -$1.25 | stop loss (-62%) |
| 12-18 22:05 | SLOP | -$0.96 | stop loss (-47%) |
| 12-19 01:15 | Shonen | -$1.41 | stop loss (-70%) |
| 12-19 01:50 | RATTLE | -$1.83 | stop loss (-91%) |

**Alert scorecard** (13255 FOMO alerts logged, 249 bought; 5062 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11964 | -22% | -28% | 25% | +9% | -22% |
| 6 hours | 11840 | -35% | -54% | 19% | -28% | -35% |
| 24 hours | 11445 | +234% | -72% | 14% | -23% | +240% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4620 | -13% | -18% | 28% |
| 1 hour | Not trending | 7335 | -27% | -39% | 24% |
| 1 hour | Graduated | 9294 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2666 | -60% | -100% | 10% |
| 6 hours | Trending | 4567 | -29% | -42% | 20% |
| 6 hours | Not trending | 7264 | -39% | -63% | 18% |
| 6 hours | Graduated | 9194 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2642 | -67% | -100% | 7% |
| 24 hours | Trending | 4424 | -31% | -65% | 16% |
| 24 hours | Not trending | 7012 | +402% | -77% | 13% |
| 24 hours | Graduated | 8898 | -30% | -61% | 16% |
| 24 hours | Still bonding | 2543 | +1159% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4132 | -10% | -17% | 30% |
| 1 hour | Not copycat | 7832 | -28% | -37% | 23% |
| 6 hours | Copycat | 4095 | -24% | -40% | 22% |
| 6 hours | Not copycat | 7745 | -41% | -63% | 17% |
| 24 hours | Copycat | 4004 | -33% | -67% | 11% |
| 24 hours | Not copycat | 7441 | +378% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5062 | -18% | -29% | +318% | -62% | -43% | -79% |
| skip: only … top traders still holding | 3905 | -41% | -65% | -52% | -80% | -54% | -87% |
| skip: top traders already selling | 3700 | -18% | -40% | -37% | -67% | +902% | -82% |
| skip: coin is … min old | 2341 | -5% | -9% | -15% | -24% | -27% | -50% |
| skip: market cap $… outside range | 1239 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 694 | -38% | -100% | -56% | -100% | -22% | -100% |
| skip: no DEX Screener price yet | 533 | - | - | - | - | - | - |
| skip: top traders only bought $… | 440 | -17% | -6% | -22% | -13% | -30% | -37% |
| skip: already holding it | 92 | +5% | -27% | -44% | -63% | -19% | -87% |
| skip: already up …% since the alert | 26 | -15% | -37% | -68% | -75% | -84% | -92% |
| skip: bought it recently | 25 | -1% | -34% | -45% | -63% | -66% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
