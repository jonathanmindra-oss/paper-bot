# Paper-trading scoreboard

Updated 2026-12-17 14:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $24.72 (-75.3%) = cash $16.69 + open coins $8.03 (started $100.00)
- Closed trades: 226 | wins 60 | open 3
- Profit: -$75.11 | average win +$4.13 | average loss -$1.94
- Profit without the single best trade: -$87.75
- How trades ended: stop loss 165, take profit 59, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +17% |
| ODALL | 12-15 21:10 | $3.02 | -11% |
| right | 12-17 14:40 | $2.00 | -17% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-16 23:35 | BOOMER | -$0.91 | stop loss (-41%) |
| 12-16 22:25 | REVV | -$0.95 | stop loss (-43%) |
| 12-16 23:15 | XingXing | -$1.77 | stop loss (-85%) |
| 12-17 00:25 | OUTBID | -$1.67 | stop loss (-83%) |
| 12-17 00:40 | lil | -$1.70 | stop loss (-85%) |
| 12-17 00:55 | 2ihr4q1G | -$1.87 | stop loss (-93%) |
| 12-17 01:45 | PQC | -$0.97 | stop loss (-48%) |
| 12-17 02:10 | Pablito | +$2.60 | take profit (+134%) |
| 12-17 02:30 | MMGA | -$1.77 | stop loss (-88%) |
| 12-17 07:05 | TOYS | -$0.87 | stop loss (-43%) |

**Alert scorecard** (12221 FOMO alerts logged, 229 bought; 4452 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 10998 | -21% | -28% | 25% | +10% | -22% |
| 6 hours | 10914 | -35% | -54% | 19% | -28% | -35% |
| 24 hours | 10105 | +268% | -73% | 13% | -26% | +275% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4285 | -13% | -18% | 28% |
| 1 hour | Not trending | 6704 | -26% | -39% | 24% |
| 1 hour | Graduated | 8559 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2435 | -58% | -100% | 10% |
| 6 hours | Trending | 4266 | -30% | -43% | 20% |
| 6 hours | Not trending | 6639 | -39% | -62% | 18% |
| 6 hours | Graduated | 8514 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2396 | -66% | -100% | 7% |
| 24 hours | Trending | 3954 | -34% | -66% | 15% |
| 24 hours | Not trending | 6142 | +463% | -78% | 13% |
| 24 hours | Graduated | 7860 | -32% | -62% | 16% |
| 24 hours | Still bonding | 2241 | +1321% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3893 | -9% | -16% | 30% |
| 1 hour | Not copycat | 7105 | -28% | -38% | 23% |
| 6 hours | Copycat | 3880 | -24% | -40% | 22% |
| 6 hours | Not copycat | 7034 | -41% | -64% | 17% |
| 24 hours | Copycat | 3638 | -33% | -68% | 12% |
| 24 hours | Not copycat | 6467 | +437% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4452 | -18% | -29% | +362% | -61% | -44% | -81% |
| skip: only … top traders still holding | 3582 | -41% | -65% | -53% | -79% | -53% | -86% |
| skip: top traders already selling | 3434 | -17% | -40% | -36% | -67% | +1024% | -82% |
| skip: coin is … min old | 2109 | -5% | -9% | -16% | -25% | -28% | -52% |
| skip: market cap $… outside range | 1194 | -5% | -2% | -11% | -8% | -17% | -23% |
| skip: liquidity only $… | 631 | -35% | -100% | -55% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 504 | - | - | - | - | - | - |
| skip: top traders only bought $… | 392 | -16% | -5% | -21% | -11% | -33% | -35% |
| skip: already holding it | 89 | +5% | -27% | -44% | -65% | -15% | -87% |
| skip: already up …% since the alert | 24 | -12% | -37% | -73% | -77% | -87% | -92% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
