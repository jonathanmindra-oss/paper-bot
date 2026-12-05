# Paper-trading scoreboard

Updated 2026-12-05 20:00 UTC. Fake money only.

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

**Alert scorecard** (1165 FOMO alerts logged, 7 bought; 509 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1084 | -17% | -13% | 31% | -5% | -17% |
| 6 hours | 1007 | -30% | -30% | 25% | -42% | -30% |
| 24 hours | 691 | -33% | -55% | 17% | -66% | -32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 446 | -14% | -15% | 29% |
| 1 hour | Not trending | 637 | -19% | -11% | 33% |
| 1 hour | Graduated | 952 | -10% | -10% | 33% |
| 1 hour | Still bonding | 132 | -63% | -100% | 17% |
| 6 hours | Trending | 423 | -26% | -27% | 23% |
| 6 hours | Not trending | 583 | -33% | -32% | 26% |
| 6 hours | Graduated | 884 | -24% | -24% | 27% |
| 6 hours | Still bonding | 123 | -74% | -100% | 9% |
| 24 hours | Trending | 292 | -12% | -51% | 16% |
| 24 hours | Not trending | 399 | -48% | -59% | 17% |
| 24 hours | Graduated | 598 | -26% | -51% | 18% |
| 24 hours | Still bonding | 93 | -73% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 320 | -9% | -11% | 35% |
| 1 hour | Not copycat | 764 | -20% | -14% | 29% |
| 6 hours | Copycat | 319 | -23% | -27% | 25% |
| 6 hours | Not copycat | 688 | -34% | -31% | 25% |
| 24 hours | Copycat | 215 | -23% | -54% | 12% |
| 24 hours | Not copycat | 476 | -37% | -55% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 509 | -9% | -15% | -28% | -33% | -46% | -75% |
| skip: top traders already selling | 276 | -26% | -29% | -47% | -58% | -62% | -75% |
| skip: coin is … min old | 227 | -1% | -6% | -1% | -8% | +7% | -45% |
| skip: only … top traders still holding | 216 | -43% | -48% | -53% | -69% | -52% | -87% |
| skip: liquidity only $… | 196 | -15% | -39% | -48% | -60% | -22% | -81% |
| skip: market cap $… outside range | 186 | -1% | -1% | -1% | -3% | -17% | -13% |
| skip: top traders only bought $… | 35 | +1% | -1% | -8% | -8% | -24% | -24% |
| skip: no DEX Screener price yet | 17 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $38.42 (-23.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
