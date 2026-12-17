# Paper-trading scoreboard

Updated 2026-12-17 17:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $23.59 (-76.4%) = cash $15.69 + open coins $7.90 (started $100.00)
- Closed trades: 227 | wins 60 | open 3
- Profit: -$76.11 | average win +$4.13 | average loss -$1.94
- Profit without the single best trade: -$88.75
- How trades ended: stop loss 166, take profit 59, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +17% |
| ODALL | 12-15 21:10 | $3.02 | -12% |
| SATOSHI | 12-17 17:15 | $2.00 | -23% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-16 22:25 | REVV | -$0.95 | stop loss (-43%) |
| 12-16 23:15 | XingXing | -$1.77 | stop loss (-85%) |
| 12-17 00:25 | OUTBID | -$1.67 | stop loss (-83%) |
| 12-17 00:40 | lil | -$1.70 | stop loss (-85%) |
| 12-17 00:55 | 2ihr4q1G | -$1.87 | stop loss (-93%) |
| 12-17 01:45 | PQC | -$0.97 | stop loss (-48%) |
| 12-17 02:10 | Pablito | +$2.60 | take profit (+134%) |
| 12-17 02:30 | MMGA | -$1.77 | stop loss (-88%) |
| 12-17 07:05 | TOYS | -$0.87 | stop loss (-43%) |
| 12-17 14:50 | right | -$1.00 | stop loss (-49%) |

**Alert scorecard** (12290 FOMO alerts logged, 230 bought; 4495 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11074 | -21% | -28% | 25% | +9% | -22% |
| 6 hours | 10959 | -35% | -54% | 19% | -28% | -35% |
| 24 hours | 10246 | +264% | -73% | 14% | -27% | +270% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4303 | -13% | -18% | 28% |
| 1 hour | Not trending | 6762 | -26% | -39% | 24% |
| 1 hour | Graduated | 8605 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2465 | -58% | -100% | 10% |
| 6 hours | Trending | 4276 | -30% | -43% | 20% |
| 6 hours | Not trending | 6674 | -39% | -62% | 18% |
| 6 hours | Graduated | 8541 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2414 | -66% | -100% | 7% |
| 24 hours | Trending | 4002 | -35% | -66% | 15% |
| 24 hours | Not trending | 6235 | +456% | -78% | 13% |
| 24 hours | Graduated | 7981 | -32% | -62% | 16% |
| 24 hours | Still bonding | 2261 | +1308% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3901 | -9% | -16% | 30% |
| 1 hour | Not copycat | 7173 | -28% | -39% | 23% |
| 6 hours | Copycat | 3888 | -24% | -40% | 22% |
| 6 hours | Not copycat | 7071 | -41% | -64% | 17% |
| 24 hours | Copycat | 3689 | -33% | -67% | 12% |
| 24 hours | Not copycat | 6557 | +431% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4495 | -18% | -29% | +360% | -61% | -43% | -81% |
| skip: only … top traders still holding | 3601 | -41% | -65% | -53% | -79% | -53% | -86% |
| skip: top traders already selling | 3455 | -18% | -40% | -36% | -67% | +1011% | -82% |
| skip: coin is … min old | 2123 | -5% | -9% | -16% | -25% | -28% | -52% |
| skip: market cap $… outside range | 1196 | -5% | -2% | -11% | -8% | -17% | -23% |
| skip: liquidity only $… | 636 | -35% | -100% | -55% | -100% | -52% | -100% |
| skip: no DEX Screener price yet | 505 | - | - | - | - | - | - |
| skip: top traders only bought $… | 398 | -16% | -5% | -20% | -11% | -32% | -35% |
| skip: already holding it | 89 | +5% | -27% | -44% | -65% | -15% | -87% |
| skip: already up …% since the alert | 24 | -12% | -37% | -73% | -77% | -87% | -92% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
