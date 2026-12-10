# Paper-trading scoreboard

Updated 2026-12-10 00:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $78.82 (-21.2%) = cash $67.72 + open coins $11.10 (started $100.00)
- Closed trades: 12 | wins 2 | open 2
- Profit: -$15.34 | average win +$16.61 | average loss -$4.86
- Profit without the single best trade: -$39.79
- How trades ended: stop loss 9, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| DEKO | 12-09 23:45 | $8.47 | -34% |
| RUNES | 12-10 00:35 | $8.47 | -34% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |

**Alert scorecard** (2359 FOMO alerts logged, 14 bought; 1187 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2172 | -18% | -17% | 30% | -19% | -18% |
| 6 hours | 2097 | -28% | -35% | 23% | -46% | -28% |
| 24 hours | 1904 | -29% | -55% | 18% | -67% | -29% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 922 | -13% | -17% | 28% |
| 1 hour | Not trending | 1246 | -22% | -18% | 30% |
| 1 hour | Graduated | 1846 | -11% | -13% | 32% |
| 1 hour | Still bonding | 323 | -61% | -100% | 15% |
| 6 hours | Trending | 879 | -22% | -32% | 23% |
| 6 hours | Not trending | 1214 | -32% | -38% | 23% |
| 6 hours | Graduated | 1788 | -22% | -29% | 26% |
| 6 hours | Still bonding | 306 | -62% | -100% | 10% |
| 24 hours | Trending | 804 | -18% | -52% | 19% |
| 24 hours | Not trending | 1099 | -37% | -60% | 18% |
| 24 hours | Graduated | 1626 | -25% | -49% | 20% |
| 24 hours | Still bonding | 278 | -51% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 515 | -5% | -12% | 35% |
| 1 hour | Not copycat | 1657 | -22% | -20% | 28% |
| 6 hours | Copycat | 501 | -18% | -28% | 28% |
| 6 hours | Not copycat | 1596 | -31% | -38% | 22% |
| 24 hours | Copycat | 481 | -16% | -53% | 16% |
| 24 hours | Not copycat | 1423 | -34% | -57% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1187 | -11% | -13% | -31% | -37% | -47% | -69% |
| skip: top traders already selling | 576 | -24% | -34% | -39% | -63% | -41% | -73% |
| skip: only … top traders still holding | 527 | -37% | -48% | -38% | -67% | -37% | -81% |
| skip: liquidity only $… | 401 | -19% | -38% | -43% | -59% | -27% | -72% |
| skip: coin is … min old | 396 | -4% | -8% | -6% | -16% | -21% | -46% |
| skip: market cap $… outside range | 283 | -1% | -1% | -2% | -1% | -12% | -10% |
| skip: top traders only bought $… | 83 | -1% | -0% | -1% | +0% | -8% | -19% |
| skip: no DEX Screener price yet | 68 | - | - | - | - | - | - |
| skip: already holding it | 8 | -52% | -49% | -79% | -86% | -85% | -90% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $43.41 (-13.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
