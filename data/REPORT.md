# Paper-trading scoreboard

Updated 2026-12-05 22:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $91.64 (-8.4%) = cash $91.64 + open coins $0.00 (started $100.00)
- Closed trades: 7 | wins 1 | open 0
- Profit: -$8.36 | average win +$24.45 | average loss -$5.47
- Profit without the single best trade: -$32.81
- How trades ended: stop loss 6, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |

**Alert scorecard** (1201 FOMO alerts logged, 7 bought; 524 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1132 | -18% | -14% | 30% | -5% | -18% |
| 6 hours | 1033 | -30% | -30% | 25% | -42% | -30% |
| 24 hours | 740 | -32% | -54% | 17% | -71% | -31% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 465 | -15% | -17% | 28% |
| 1 hour | Not trending | 666 | -20% | -12% | 32% |
| 1 hour | Graduated | 993 | -11% | -10% | 32% |
| 1 hour | Still bonding | 139 | -65% | -100% | 17% |
| 6 hours | Trending | 431 | -26% | -27% | 24% |
| 6 hours | Not trending | 601 | -34% | -32% | 26% |
| 6 hours | Graduated | 908 | -24% | -24% | 27% |
| 6 hours | Still bonding | 125 | -74% | -100% | 10% |
| 24 hours | Trending | 322 | -12% | -48% | 18% |
| 24 hours | Not trending | 418 | -47% | -59% | 17% |
| 24 hours | Graduated | 643 | -26% | -49% | 19% |
| 24 hours | Still bonding | 97 | -68% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 322 | -10% | -11% | 35% |
| 1 hour | Not copycat | 810 | -21% | -15% | 29% |
| 6 hours | Copycat | 320 | -23% | -27% | 25% |
| 6 hours | Not copycat | 713 | -34% | -31% | 25% |
| 24 hours | Copycat | 236 | -23% | -53% | 13% |
| 24 hours | Not copycat | 504 | -36% | -55% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 524 | -10% | -14% | -28% | -33% | -44% | -73% |
| skip: top traders already selling | 279 | -26% | -30% | -47% | -58% | -58% | -75% |
| skip: coin is … min old | 237 | -2% | -6% | -2% | -9% | +10% | -42% |
| skip: only … top traders still holding | 222 | -44% | -50% | -53% | -68% | -51% | -83% |
| skip: liquidity only $… | 207 | -18% | -41% | -48% | -59% | -23% | -82% |
| skip: market cap $… outside range | 186 | -1% | -1% | -1% | -3% | -17% | -13% |
| skip: top traders only bought $… | 40 | +3% | -0% | -7% | -7% | -23% | -21% |
| skip: no DEX Screener price yet | 18 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $38.90 (-22.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
