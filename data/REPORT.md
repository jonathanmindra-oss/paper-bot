# Paper-trading scoreboard

Updated 2026-12-06 16:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $88.50 (-11.5%) = cash $82.48 + open coins $6.02 (started $100.00)
- Closed trades: 7 | wins 1 | open 1
- Profit: -$8.36 | average win +$24.45 | average loss -$5.47
- Profit without the single best trade: -$32.81
- How trades ended: stop loss 6, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| FAIR | 12-06 15:45 | $9.16 | -34% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |

**Alert scorecard** (1361 FOMO alerts logged, 8 bought; 600 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1270 | -17% | -15% | 30% | -5% | -17% |
| 6 hours | 1245 | -31% | -32% | 24% | -49% | -31% |
| 24 hours | 1031 | -32% | -53% | 18% | -75% | -32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 521 | -12% | -18% | 27% |
| 1 hour | Not trending | 748 | -20% | -14% | 31% |
| 1 hour | Graduated | 1115 | -11% | -12% | 32% |
| 1 hour | Still bonding | 155 | -54% | -100% | 16% |
| 6 hours | Trending | 507 | -26% | -31% | 23% |
| 6 hours | Not trending | 737 | -34% | -33% | 24% |
| 6 hours | Graduated | 1093 | -24% | -27% | 26% |
| 6 hours | Still bonding | 152 | -77% | -100% | 9% |
| 24 hours | Trending | 429 | -17% | -52% | 18% |
| 24 hours | Not trending | 601 | -42% | -53% | 18% |
| 24 hours | Graduated | 906 | -27% | -47% | 19% |
| 24 hours | Still bonding | 125 | -67% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 357 | -9% | -12% | 34% |
| 1 hour | Not copycat | 913 | -20% | -17% | 28% |
| 6 hours | Copycat | 349 | -20% | -27% | 27% |
| 6 hours | Not copycat | 896 | -35% | -34% | 23% |
| 24 hours | Copycat | 320 | -31% | -55% | 11% |
| 24 hours | Not copycat | 711 | -32% | -49% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 600 | -10% | -15% | -31% | -35% | -47% | -68% |
| skip: top traders already selling | 306 | -23% | -30% | -44% | -57% | -55% | -73% |
| skip: only … top traders still holding | 276 | -37% | -51% | -53% | -74% | -52% | -83% |
| skip: coin is … min old | 259 | -4% | -8% | -6% | -15% | -12% | -42% |
| skip: liquidity only $… | 232 | -18% | -38% | -47% | -65% | -17% | -72% |
| skip: market cap $… outside range | 196 | -1% | -1% | -1% | -3% | -17% | -13% |
| skip: top traders only bought $… | 49 | +1% | -0% | +0% | +1% | -15% | -24% |
| skip: no DEX Screener price yet | 29 | - | - | - | - | - | - |
| skip: already holding it | 3 | -28% | -28% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.87 (-16.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
