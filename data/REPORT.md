# Paper-trading scoreboard

Updated 2026-12-06 05:30 UTC. Fake money only.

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

**Alert scorecard** (1303 FOMO alerts logged, 7 bought; 571 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1227 | -18% | -15% | 30% | -5% | -18% |
| 6 hours | 1159 | -33% | -32% | 23% | -49% | -32% |
| 24 hours | 934 | -31% | -49% | 18% | -75% | -31% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 500 | -16% | -18% | 27% |
| 1 hour | Not trending | 726 | -20% | -14% | 31% |
| 1 hour | Graduated | 1075 | -11% | -12% | 32% |
| 1 hour | Still bonding | 152 | -66% | -100% | 15% |
| 6 hours | Trending | 472 | -28% | -32% | 22% |
| 6 hours | Not trending | 686 | -36% | -34% | 23% |
| 6 hours | Graduated | 1015 | -26% | -27% | 25% |
| 6 hours | Still bonding | 144 | -77% | -100% | 8% |
| 24 hours | Trending | 395 | -16% | -48% | 18% |
| 24 hours | Not trending | 539 | -42% | -51% | 18% |
| 24 hours | Graduated | 821 | -26% | -43% | 19% |
| 24 hours | Still bonding | 113 | -65% | -100% | 11% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 340 | -9% | -12% | 34% |
| 1 hour | Not copycat | 887 | -22% | -17% | 28% |
| 6 hours | Copycat | 329 | -24% | -30% | 24% |
| 6 hours | Not copycat | 830 | -36% | -34% | 22% |
| 24 hours | Copycat | 303 | -30% | -54% | 11% |
| 24 hours | Not copycat | 631 | -31% | -44% | 22% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 571 | -11% | -15% | -30% | -35% | -44% | -67% |
| skip: top traders already selling | 299 | -24% | -30% | -49% | -60% | -55% | -72% |
| skip: only … top traders still holding | 258 | -44% | -55% | -55% | -72% | -51% | -82% |
| skip: coin is … min old | 250 | -3% | -7% | -7% | -15% | -2% | -36% |
| skip: liquidity only $… | 225 | -19% | -39% | -49% | -73% | -17% | -72% |
| skip: market cap $… outside range | 186 | -1% | -1% | -1% | -3% | -16% | -13% |
| skip: top traders only bought $… | 44 | -3% | -1% | -2% | -7% | -25% | -24% |
| skip: no DEX Screener price yet | 29 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $39.98 (-20.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
