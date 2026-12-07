# Paper-trading scoreboard

Updated 2026-12-07 21:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $59.82 (-40.2%) = cash $49.79 + open coins $10.03 (started $100.00)
- Closed trades: 83 | wins 21 | open 3
- Profit: -$39.48 | average win +$6.29 | average loss -$2.77
- Profit without the single best trade: -$52.12
- How trades ended: stop loss 62, take profit 21

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -1% |
| SATS | 12-07 21:15 | $3.63 | -7% |
| PUPPE | 12-07 21:20 | $3.63 | -10% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 05:55 | Singularity | -$1.69 | stop loss (-47%) |
| 12-07 07:40 | GOON | -$1.41 | stop loss (-40%) |
| 12-07 09:55 | DOOM | -$1.55 | stop loss (-46%) |
| 12-07 14:20 | BASALT | -$2.15 | stop loss (-66%) |
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |
| 12-07 16:05 | Poppy | +$4.84 | take profit (+152%) |
| 12-07 17:10 | Thriller | -$1.82 | stop loss (-50%) |
| 12-07 20:00 | MIAOMIAO | +$6.01 | take profit (+179%) |
| 12-07 20:50 | 52iPuUUE | -$3.25 | stop loss (-85%) |

**Alert scorecard** (3971 FOMO alerts logged, 86 bought; 1291 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3627 | -18% | -31% | 25% | +38% | -19% |
| 6 hours | 3374 | -37% | -55% | 19% | -35% | -38% |
| 24 hours | 2881 | -40% | -74% | 12% | +0% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1422 | -13% | -22% | 27% |
| 1 hour | Not trending | 2205 | -21% | -41% | 24% |
| 1 hour | Graduated | 2848 | -10% | -19% | 29% |
| 1 hour | Still bonding | 779 | -48% | -100% | 10% |
| 6 hours | Trending | 1328 | -33% | -46% | 19% |
| 6 hours | Not trending | 2046 | -40% | -63% | 19% |
| 6 hours | Graduated | 2649 | -30% | -40% | 22% |
| 6 hours | Still bonding | 725 | -65% | -100% | 6% |
| 24 hours | Trending | 1106 | -30% | -67% | 13% |
| 24 hours | Not trending | 1775 | -45% | -79% | 12% |
| 24 hours | Graduated | 2300 | -35% | -63% | 14% |
| 24 hours | Still bonding | 581 | -59% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1448 | -9% | -17% | 31% |
| 1 hour | Not copycat | 2179 | -24% | -46% | 21% |
| 6 hours | Copycat | 1318 | -28% | -37% | 24% |
| 6 hours | Not copycat | 2056 | -43% | -70% | 15% |
| 24 hours | Copycat | 1163 | -33% | -66% | 11% |
| 24 hours | Not copycat | 1718 | -44% | -81% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1291 | -18% | -36% | +1380% | -69% | -60% | -87% |
| skip: only … top traders still holding | 1250 | -39% | -68% | -55% | -81% | -49% | -88% |
| skip: top traders already selling | 1071 | -23% | -43% | -47% | -70% | -57% | -82% |
| skip: coin is … min old | 727 | -5% | -10% | -16% | -25% | -26% | -54% |
| skip: market cap $… outside range | 368 | -4% | -2% | -4% | -3% | -14% | -14% |
| skip: liquidity only $… | 180 | +28% | -100% | -42% | -100% | -29% | -95% |
| skip: top traders only bought $… | 136 | -18% | -5% | -16% | -8% | -24% | -26% |
| skip: no DEX Screener price yet | 97 | - | - | - | - | - | - |
| skip: already holding it | 33 | +46% | -41% | -46% | -79% | +6% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
