# Paper-trading scoreboard

Updated 2026-12-07 02:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $87.34 (-12.7%) = cash $87.34 + open coins $0.00 (started $100.00)
- Closed trades: 8 | wins 1 | open 0
- Profit: -$12.66 | average win +$24.45 | average loss -$5.30
- Profit without the single best trade: -$37.11
- How trades ended: stop loss 7, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |

**Alert scorecard** (1501 FOMO alerts logged, 8 bought; 688 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1395 | -15% | -15% | 30% | -16% | -15% |
| 6 hours | 1319 | -28% | -32% | 24% | -54% | -28% |
| 24 hours | 1193 | -36% | -56% | 16% | -76% | -36% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 590 | -11% | -18% | 28% |
| 1 hour | Not trending | 804 | -18% | -14% | 32% |
| 1 hour | Graduated | 1215 | -9% | -12% | 32% |
| 1 hour | Still bonding | 180 | -55% | -100% | 16% |
| 6 hours | Trending | 547 | -19% | -30% | 23% |
| 6 hours | Not trending | 771 | -35% | -33% | 24% |
| 6 hours | Graduated | 1155 | -25% | -26% | 25% |
| 6 hours | Still bonding | 164 | -53% | -100% | 10% |
| 24 hours | Trending | 486 | -22% | -55% | 16% |
| 24 hours | Not trending | 706 | -46% | -59% | 16% |
| 24 hours | Graduated | 1044 | -31% | -52% | 17% |
| 24 hours | Still bonding | 149 | -72% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 379 | -2% | -11% | 36% |
| 1 hour | Not copycat | 1016 | -20% | -18% | 28% |
| 6 hours | Copycat | 362 | -20% | -26% | 26% |
| 6 hours | Not copycat | 957 | -32% | -34% | 23% |
| 24 hours | Copycat | 332 | -32% | -54% | 10% |
| 24 hours | Not copycat | 861 | -38% | -57% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 688 | -12% | -16% | -26% | -35% | -49% | -71% |
| skip: top traders already selling | 345 | -19% | -31% | -46% | -60% | -55% | -73% |
| skip: only … top traders still holding | 299 | -36% | -50% | -38% | -71% | -57% | -87% |
| skip: coin is … min old | 280 | -4% | -8% | -8% | -18% | -21% | -48% |
| skip: liquidity only $… | 258 | -13% | -38% | -47% | -65% | -26% | -72% |
| skip: market cap $… outside range | 213 | -1% | -1% | -2% | -3% | -17% | -13% |
| skip: top traders only bought $… | 54 | +0% | -0% | +1% | -3% | -15% | -24% |
| skip: no DEX Screener price yet | 38 | - | - | - | - | - | - |
| skip: already holding it | 3 | -49% | -38% | -88% | -88% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.09 (-15.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
