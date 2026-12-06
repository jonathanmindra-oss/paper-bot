# Paper-trading scoreboard

Updated 2026-12-06 12:45 UTC. Fake money only.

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

**Alert scorecard** (1332 FOMO alerts logged, 7 bought; 574 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1251 | -18% | -15% | 29% | -5% | -18% |
| 6 hours | 1233 | -31% | -32% | 24% | -49% | -31% |
| 24 hours | 1001 | -33% | -52% | 18% | -75% | -32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 509 | -16% | -18% | 27% |
| 1 hour | Not trending | 741 | -20% | -14% | 31% |
| 1 hour | Graduated | 1099 | -12% | -12% | 31% |
| 1 hour | Still bonding | 152 | -66% | -100% | 15% |
| 6 hours | Trending | 503 | -26% | -31% | 23% |
| 6 hours | Not trending | 729 | -35% | -33% | 24% |
| 6 hours | Graduated | 1081 | -25% | -27% | 26% |
| 6 hours | Still bonding | 152 | -77% | -100% | 9% |
| 24 hours | Trending | 420 | -19% | -53% | 17% |
| 24 hours | Not trending | 580 | -43% | -51% | 18% |
| 24 hours | Graduated | 879 | -28% | -46% | 19% |
| 24 hours | Still bonding | 122 | -68% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 349 | -9% | -12% | 34% |
| 1 hour | Not copycat | 902 | -22% | -18% | 28% |
| 6 hours | Copycat | 343 | -21% | -28% | 26% |
| 6 hours | Not copycat | 890 | -35% | -33% | 23% |
| 24 hours | Copycat | 318 | -31% | -55% | 10% |
| 24 hours | Not copycat | 683 | -33% | -47% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 574 | -11% | -15% | -31% | -35% | -47% | -68% |
| skip: top traders already selling | 303 | -23% | -30% | -45% | -57% | -56% | -73% |
| skip: only … top traders still holding | 266 | -44% | -55% | -52% | -71% | -53% | -83% |
| skip: coin is … min old | 256 | -4% | -8% | -6% | -15% | -9% | -38% |
| skip: liquidity only $… | 227 | -19% | -39% | -47% | -65% | -18% | -72% |
| skip: market cap $… outside range | 191 | -1% | -1% | -1% | -3% | -17% | -13% |
| skip: top traders only bought $… | 48 | +3% | +0% | -7% | -7% | -26% | -24% |
| skip: no DEX Screener price yet | 29 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.15 (-15.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
