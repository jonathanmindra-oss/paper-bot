# Paper-trading scoreboard

Updated 2026-12-06 17:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $62.35 (-37.7%) = cash $58.66 + open coins $3.69 (started $100.00)
- Closed trades: 66 | wins 16 | open 1
- Profit: -$37.60 | average win +$6.79 | average loss -$2.92
- Profit without the single best trade: -$50.24
- How trades ended: stop loss 50, take profit 16

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ELEPHANT | 12-06 17:10 | $3.74 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 22:45 | worth | -$1.79 | stop loss (-48%) |
| 12-05 23:10 | POLYBEAR | -$1.48 | stop loss (-40%) |
| 12-05 23:35 | INU | -$1.56 | stop loss (-44%) |
| 12-06 02:05 | CHUCHU | -$1.47 | stop loss (-43%) |
| 12-06 03:10 | TEST | +$4.12 | take profit (+130%) |
| 12-06 03:25 | ALM | -$1.78 | stop loss (-49%) |
| 12-06 04:05 | inbox | +$3.96 | take profit (+120%) |
| 12-06 04:20 | pls | -$1.92 | stop loss (-51%) |
| 12-06 14:15 | Orion | +$5.06 | take profit (+148%) |
| 12-06 16:10 | FAIR | -$1.73 | stop loss (-44%) |

**Alert scorecard** (2980 FOMO alerts logged, 67 bought; 925 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2734 | -16% | -30% | 25% | +48% | -18% |
| 6 hours | 2623 | -37% | -54% | 19% | -30% | -38% |
| 24 hours | 2167 | -38% | -71% | 13% | +32% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1037 | -14% | -23% | 26% |
| 1 hour | Not trending | 1697 | -18% | -38% | 24% |
| 1 hour | Graduated | 2174 | -10% | -18% | 29% |
| 1 hour | Still bonding | 560 | -40% | -100% | 10% |
| 6 hours | Trending | 994 | -35% | -45% | 19% |
| 6 hours | Not trending | 1629 | -39% | -60% | 20% |
| 6 hours | Graduated | 2105 | -30% | -39% | 22% |
| 6 hours | Still bonding | 518 | -67% | -100% | 6% |
| 24 hours | Trending | 832 | -31% | -66% | 13% |
| 24 hours | Not trending | 1335 | -42% | -76% | 13% |
| 24 hours | Graduated | 1734 | -31% | -59% | 15% |
| 24 hours | Still bonding | 433 | -65% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1118 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1616 | -19% | -44% | 22% |
| 6 hours | Copycat | 1095 | -30% | -36% | 23% |
| 6 hours | Not copycat | 1528 | -43% | -68% | 16% |
| 24 hours | Copycat | 974 | -34% | -65% | 11% |
| 24 hours | Not copycat | 1193 | -41% | -78% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 958 | -40% | -70% | -58% | -81% | -51% | -88% |
| skip: under … FOMO traders | 925 | -16% | -33% | +1981% | -66% | -63% | -86% |
| skip: top traders already selling | 736 | -24% | -41% | -47% | -65% | -60% | -81% |
| skip: coin is … min old | 541 | -6% | -10% | -14% | -24% | -19% | -49% |
| skip: market cap $… outside range | 318 | -5% | -2% | -7% | -5% | -20% | -15% |
| skip: liquidity only $… | 139 | +61% | -100% | -31% | -100% | -13% | -95% |
| skip: top traders only bought $… | 109 | -15% | -4% | -16% | -9% | -23% | -25% |
| skip: no DEX Screener price yet | 67 | - | - | - | - | - | - |
| skip: already holding it | 25 | +37% | -41% | -43% | -82% | +23% | -94% |
| skip: bought it recently | 8 | -47% | -46% | -74% | -80% | -95% | -93% |
| skip: already up …% since the alert | 6 | +29% | -58% | -81% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
