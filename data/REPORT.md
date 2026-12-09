# Paper-trading scoreboard

Updated 2026-12-09 20:26 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $89.38 (-10.6%) = cash $89.38 + open coins $0.00 (started $100.00)
- Closed trades: 11 | wins 2 | open 0
- Profit: -$10.62 | average win +$16.61 | average loss -$4.87
- Profit without the single best trade: -$35.07
- How trades ended: stop loss 8, take profit 2, time limit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |

**Alert scorecard** (2266 FOMO alerts logged, 11 bought; 1146 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2102 | -18% | -17% | 29% | -16% | -18% |
| 6 hours | 2028 | -29% | -36% | 23% | -46% | -28% |
| 24 hours | 1857 | -30% | -55% | 18% | -67% | -29% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 881 | -13% | -16% | 28% |
| 1 hour | Not trending | 1217 | -21% | -17% | 31% |
| 1 hour | Graduated | 1792 | -10% | -13% | 32% |
| 1 hour | Still bonding | 307 | -60% | -100% | 15% |
| 6 hours | Trending | 849 | -21% | -31% | 23% |
| 6 hours | Not trending | 1178 | -34% | -41% | 23% |
| 6 hours | Graduated | 1729 | -23% | -30% | 26% |
| 6 hours | Still bonding | 299 | -63% | -100% | 8% |
| 24 hours | Trending | 785 | -17% | -52% | 19% |
| 24 hours | Not trending | 1071 | -39% | -60% | 18% |
| 24 hours | Graduated | 1584 | -26% | -49% | 20% |
| 24 hours | Still bonding | 273 | -50% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 501 | -5% | -12% | 35% |
| 1 hour | Not copycat | 1601 | -22% | -19% | 28% |
| 6 hours | Copycat | 501 | -18% | -28% | 28% |
| 6 hours | Not copycat | 1527 | -32% | -39% | 22% |
| 24 hours | Copycat | 481 | -16% | -53% | 16% |
| 24 hours | Not copycat | 1376 | -34% | -57% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1146 | -12% | -13% | -31% | -37% | -46% | -68% |
| skip: top traders already selling | 554 | -22% | -33% | -39% | -62% | -41% | -73% |
| skip: only … top traders still holding | 505 | -35% | -46% | -40% | -70% | -37% | -81% |
| skip: coin is … min old | 390 | -4% | -8% | -9% | -16% | -23% | -46% |
| skip: liquidity only $… | 390 | -19% | -38% | -43% | -59% | -27% | -72% |
| skip: market cap $… outside range | 266 | -1% | -1% | -2% | -1% | -12% | -10% |
| skip: top traders only bought $… | 81 | -1% | -1% | -2% | -1% | -8% | -19% |
| skip: no DEX Screener price yet | 62 | - | - | - | - | - | - |
| skip: already holding it | 4 | -52% | -49% | -79% | -86% | -85% | -90% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $43.02 (-14.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
