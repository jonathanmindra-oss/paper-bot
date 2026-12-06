# Paper-trading scoreboard

Updated 2026-12-06 21:25 UTC. Fake money only.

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

**Alert scorecard** (1419 FOMO alerts logged, 8 bought; 624 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1321 | -17% | -15% | 30% | -16% | -17% |
| 6 hours | 1271 | -28% | -32% | 24% | -49% | -28% |
| 24 hours | 1132 | -35% | -55% | 17% | -76% | -34% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 549 | -13% | -18% | 28% |
| 1 hour | Not trending | 771 | -20% | -14% | 31% |
| 1 hour | Graduated | 1157 | -12% | -12% | 32% |
| 1 hour | Still bonding | 164 | -56% | -100% | 15% |
| 6 hours | Trending | 521 | -18% | -30% | 24% |
| 6 hours | Not trending | 749 | -34% | -33% | 24% |
| 6 hours | Graduated | 1115 | -25% | -27% | 26% |
| 6 hours | Still bonding | 156 | -51% | -100% | 11% |
| 24 hours | Trending | 465 | -20% | -54% | 17% |
| 24 hours | Not trending | 666 | -45% | -57% | 17% |
| 24 hours | Graduated | 993 | -30% | -51% | 18% |
| 24 hours | Still bonding | 139 | -71% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 362 | -9% | -12% | 34% |
| 1 hour | Not copycat | 959 | -20% | -17% | 28% |
| 6 hours | Copycat | 357 | -20% | -26% | 26% |
| 6 hours | Not copycat | 914 | -31% | -34% | 23% |
| 24 hours | Copycat | 322 | -32% | -55% | 11% |
| 24 hours | Not copycat | 810 | -36% | -55% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 624 | -10% | -14% | -25% | -34% | -47% | -68% |
| skip: top traders already selling | 322 | -25% | -31% | -44% | -57% | -55% | -73% |
| skip: only … top traders still holding | 278 | -37% | -51% | -37% | -71% | -54% | -83% |
| skip: coin is … min old | 267 | -4% | -8% | -8% | -16% | -20% | -46% |
| skip: liquidity only $… | 241 | -19% | -39% | -47% | -65% | -24% | -72% |
| skip: market cap $… outside range | 206 | -1% | -1% | -2% | -3% | -17% | -13% |
| skip: top traders only bought $… | 54 | +0% | -0% | +2% | +1% | -11% | -24% |
| skip: no DEX Screener price yet | 37 | - | - | - | - | - | - |
| skip: already holding it | 3 | -49% | -38% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.96 (-16.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
