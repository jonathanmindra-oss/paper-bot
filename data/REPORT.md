# Paper-trading scoreboard

Updated 2026-12-06 08:10 UTC. Fake money only.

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

**Alert scorecard** (1317 FOMO alerts logged, 7 bought; 572 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1236 | -18% | -15% | 29% | -5% | -18% |
| 6 hours | 1193 | -33% | -33% | 22% | -49% | -33% |
| 24 hours | 960 | -31% | -50% | 18% | -75% | -31% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 504 | -16% | -18% | 27% |
| 1 hour | Not trending | 731 | -20% | -14% | 31% |
| 1 hour | Graduated | 1084 | -12% | -12% | 31% |
| 1 hour | Still bonding | 152 | -66% | -100% | 15% |
| 6 hours | Trending | 486 | -28% | -32% | 22% |
| 6 hours | Not trending | 706 | -36% | -35% | 23% |
| 6 hours | Graduated | 1044 | -27% | -29% | 24% |
| 6 hours | Still bonding | 149 | -77% | -100% | 8% |
| 24 hours | Trending | 406 | -17% | -50% | 17% |
| 24 hours | Not trending | 554 | -42% | -50% | 18% |
| 24 hours | Graduated | 845 | -27% | -43% | 19% |
| 24 hours | Still bonding | 115 | -66% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 344 | -9% | -12% | 33% |
| 1 hour | Not copycat | 892 | -22% | -17% | 28% |
| 6 hours | Copycat | 332 | -24% | -31% | 24% |
| 6 hours | Not copycat | 861 | -36% | -35% | 22% |
| 24 hours | Copycat | 308 | -30% | -54% | 11% |
| 24 hours | Not copycat | 652 | -32% | -44% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 572 | -11% | -15% | -31% | -35% | -45% | -67% |
| skip: top traders already selling | 302 | -23% | -30% | -48% | -60% | -55% | -73% |
| skip: only … top traders still holding | 264 | -44% | -52% | -56% | -77% | -51% | -82% |
| skip: coin is … min old | 251 | -3% | -7% | -7% | -15% | -4% | -36% |
| skip: liquidity only $… | 226 | -19% | -39% | -49% | -71% | -17% | -72% |
| skip: market cap $… outside range | 186 | -1% | -1% | -1% | -3% | -16% | -13% |
| skip: top traders only bought $… | 47 | -3% | -1% | -7% | -10% | -25% | -24% |
| skip: no DEX Screener price yet | 29 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $40.10 (-19.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
