# Paper-trading scoreboard

Updated 2026-12-07 22:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $58.39 (-41.6%) = cash $47.97 + open coins $10.42 (started $100.00)
- Closed trades: 84 | wins 21 | open 3
- Profit: -$41.41 | average win +$6.29 | average loss -$2.75
- Profit without the single best trade: -$54.05
- How trades ended: stop loss 63, take profit 21

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -24% |
| SATS | 12-07 21:15 | $3.63 | +16% |
| AXOLOTL | 12-07 21:55 | $3.52 | +4% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 07:40 | GOON | -$1.41 | stop loss (-40%) |
| 12-07 09:55 | DOOM | -$1.55 | stop loss (-46%) |
| 12-07 14:20 | BASALT | -$2.15 | stop loss (-66%) |
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |
| 12-07 16:05 | Poppy | +$4.84 | take profit (+152%) |
| 12-07 17:10 | Thriller | -$1.82 | stop loss (-50%) |
| 12-07 20:00 | MIAOMIAO | +$6.01 | take profit (+179%) |
| 12-07 20:50 | 52iPuUUE | -$3.25 | stop loss (-85%) |
| 12-07 21:45 | PUPPE | -$1.93 | stop loss (-52%) |

**Alert scorecard** (3997 FOMO alerts logged, 87 bought; 1300 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3649 | -18% | -31% | 25% | +38% | -19% |
| 6 hours | 3411 | -37% | -56% | 19% | -31% | -37% |
| 24 hours | 2898 | -39% | -74% | 13% | +0% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1433 | -13% | -22% | 27% |
| 1 hour | Not trending | 2216 | -21% | -41% | 24% |
| 1 hour | Graduated | 2866 | -10% | -18% | 29% |
| 1 hour | Still bonding | 783 | -48% | -100% | 10% |
| 6 hours | Trending | 1344 | -31% | -45% | 19% |
| 6 hours | Not trending | 2067 | -41% | -63% | 19% |
| 6 hours | Graduated | 2681 | -29% | -40% | 22% |
| 6 hours | Still bonding | 730 | -65% | -100% | 6% |
| 24 hours | Trending | 1111 | -29% | -67% | 14% |
| 24 hours | Not trending | 1787 | -45% | -79% | 12% |
| 24 hours | Graduated | 2308 | -33% | -63% | 14% |
| 24 hours | Still bonding | 590 | -59% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1458 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2191 | -24% | -46% | 21% |
| 6 hours | Copycat | 1342 | -27% | -37% | 24% |
| 6 hours | Not copycat | 2069 | -43% | -70% | 15% |
| 24 hours | Copycat | 1172 | -30% | -66% | 12% |
| 24 hours | Not copycat | 1726 | -44% | -81% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1300 | -18% | -35% | +1372% | -69% | -60% | -87% |
| skip: only … top traders still holding | 1258 | -39% | -68% | -55% | -81% | -50% | -88% |
| skip: top traders already selling | 1077 | -23% | -43% | -46% | -71% | -52% | -82% |
| skip: coin is … min old | 731 | -5% | -10% | -16% | -25% | -27% | -54% |
| skip: market cap $… outside range | 369 | -3% | -2% | -4% | -3% | -14% | -14% |
| skip: liquidity only $… | 183 | +28% | -100% | -42% | -100% | -30% | -95% |
| skip: top traders only bought $… | 136 | -18% | -5% | -16% | -8% | -24% | -26% |
| skip: no DEX Screener price yet | 98 | - | - | - | - | - | - |
| skip: already holding it | 35 | +46% | -41% | -46% | -79% | +6% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
