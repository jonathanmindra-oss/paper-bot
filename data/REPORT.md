# Paper-trading scoreboard

Updated 2026-12-06 18:30 UTC. Fake money only.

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

**Alert scorecard** (1382 FOMO alerts logged, 8 bought; 608 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1295 | -17% | -15% | 29% | -16% | -17% |
| 6 hours | 1256 | -28% | -32% | 24% | -49% | -28% |
| 24 hours | 1069 | -33% | -54% | 17% | -75% | -33% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 533 | -13% | -18% | 27% |
| 1 hour | Not trending | 761 | -20% | -14% | 31% |
| 1 hour | Graduated | 1132 | -12% | -12% | 31% |
| 1 hour | Still bonding | 163 | -56% | -100% | 15% |
| 6 hours | Trending | 513 | -19% | -31% | 23% |
| 6 hours | Not trending | 742 | -35% | -34% | 24% |
| 6 hours | Graduated | 1102 | -25% | -27% | 26% |
| 6 hours | Still bonding | 154 | -51% | -100% | 10% |
| 24 hours | Trending | 441 | -19% | -53% | 18% |
| 24 hours | Not trending | 627 | -43% | -55% | 17% |
| 24 hours | Graduated | 938 | -28% | -48% | 18% |
| 24 hours | Still bonding | 131 | -69% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 358 | -9% | -12% | 34% |
| 1 hour | Not copycat | 937 | -21% | -18% | 28% |
| 6 hours | Copycat | 352 | -20% | -27% | 26% |
| 6 hours | Not copycat | 904 | -31% | -34% | 23% |
| 24 hours | Copycat | 320 | -31% | -55% | 11% |
| 24 hours | Not copycat | 749 | -34% | -53% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 608 | -10% | -15% | -30% | -35% | -47% | -69% |
| skip: top traders already selling | 312 | -25% | -31% | -44% | -57% | -55% | -73% |
| skip: only … top traders still holding | 278 | -37% | -52% | -37% | -72% | -53% | -86% |
| skip: coin is … min old | 263 | -4% | -8% | -7% | -15% | -15% | -44% |
| skip: liquidity only $… | 233 | -19% | -39% | -47% | -66% | -19% | -72% |
| skip: market cap $… outside range | 200 | -1% | -1% | -2% | -3% | -17% | -13% |
| skip: top traders only bought $… | 50 | +1% | -0% | +0% | +1% | -17% | -24% |
| skip: no DEX Screener price yet | 32 | - | - | - | - | - | - |
| skip: already holding it | 3 | -49% | -38% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.69 (-16.6%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
