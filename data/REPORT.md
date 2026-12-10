# Paper-trading scoreboard

Updated 2026-12-10 03:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $82.59 (-17.4%) = cash $72.34 + open coins $10.25 (started $100.00)
- Closed trades: 13 | wins 2 | open 1
- Profit: -$19.19 | average win +$16.61 | average loss -$4.77
- Profit without the single best trade: -$43.64
- How trades ended: stop loss 10, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| DEKO | 12-09 23:45 | $8.47 | +22% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |

**Alert scorecard** (2411 FOMO alerts logged, 14 bought; 1250 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2221 | -18% | -16% | 30% | -21% | -18% |
| 6 hours | 2120 | -28% | -35% | 23% | -46% | -28% |
| 24 hours | 1943 | -30% | -56% | 18% | -67% | -30% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 951 | -14% | -16% | 28% |
| 1 hour | Not trending | 1266 | -22% | -17% | 31% |
| 1 hour | Graduated | 1890 | -11% | -13% | 32% |
| 1 hour | Still bonding | 328 | -60% | -100% | 15% |
| 6 hours | Trending | 892 | -23% | -32% | 23% |
| 6 hours | Not trending | 1224 | -32% | -39% | 23% |
| 6 hours | Graduated | 1802 | -22% | -30% | 25% |
| 6 hours | Still bonding | 315 | -63% | -100% | 10% |
| 24 hours | Trending | 817 | -19% | -53% | 19% |
| 24 hours | Not trending | 1125 | -38% | -61% | 18% |
| 24 hours | Graduated | 1662 | -27% | -51% | 20% |
| 24 hours | Still bonding | 281 | -51% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 519 | -6% | -12% | 35% |
| 1 hour | Not copycat | 1702 | -22% | -19% | 28% |
| 6 hours | Copycat | 501 | -18% | -28% | 28% |
| 6 hours | Not copycat | 1619 | -31% | -39% | 22% |
| 24 hours | Copycat | 484 | -16% | -53% | 16% |
| 24 hours | Not copycat | 1459 | -35% | -60% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1250 | -10% | -13% | -31% | -37% | -46% | -68% |
| skip: top traders already selling | 594 | -23% | -33% | -39% | -63% | -43% | -75% |
| skip: only … top traders still holding | 530 | -36% | -48% | -39% | -68% | -39% | -81% |
| skip: coin is … min old | 412 | -4% | -8% | -7% | -16% | -21% | -46% |
| skip: liquidity only $… | 411 | -19% | -38% | -44% | -59% | -28% | -72% |
| skip: market cap $… outside range | 285 | -1% | -1% | -2% | -1% | -12% | -10% |
| skip: top traders only bought $… | 85 | -1% | -1% | -1% | +0% | -8% | -18% |
| skip: no DEX Screener price yet | 68 | - | - | - | - | - | - |
| skip: already holding it | 8 | -37% | -30% | -79% | -86% | -85% | -90% |
| skip: bought it recently | 3 | -12% | -10% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.83 (-14.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
