# Paper-trading scoreboard

Updated 2026-12-07 20:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $88.87 (-11.1%) = cash $78.61 + open coins $10.26 (started $100.00)
- Closed trades: 8 | wins 1 | open 1
- Profit: -$12.66 | average win +$24.45 | average loss -$5.30
- Profit without the single best trade: -$37.11
- How trades ended: stop loss 7, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $8.73 | +18% |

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

**Alert scorecard** (1734 FOMO alerts logged, 9 bought; 815 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1598 | -15% | -15% | 30% | -11% | -15% |
| 6 hours | 1512 | -29% | -32% | 23% | -54% | -28% |
| 24 hours | 1325 | -32% | -55% | 17% | -79% | -32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 675 | -10% | -15% | 28% |
| 1 hour | Not trending | 922 | -19% | -14% | 31% |
| 1 hour | Graduated | 1378 | -9% | -11% | 32% |
| 1 hour | Still bonding | 220 | -57% | -100% | 16% |
| 6 hours | Trending | 640 | -22% | -31% | 23% |
| 6 hours | Not trending | 871 | -33% | -34% | 24% |
| 6 hours | Graduated | 1299 | -24% | -27% | 25% |
| 6 hours | Still bonding | 213 | -55% | -100% | 10% |
| 24 hours | Trending | 553 | -14% | -53% | 17% |
| 24 hours | Not trending | 771 | -45% | -58% | 16% |
| 24 hours | Graduated | 1161 | -31% | -50% | 18% |
| 24 hours | Still bonding | 164 | -39% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 438 | -2% | -11% | 35% |
| 1 hour | Not copycat | 1160 | -20% | -17% | 28% |
| 6 hours | Copycat | 393 | -14% | -22% | 29% |
| 6 hours | Not copycat | 1119 | -34% | -35% | 21% |
| 24 hours | Copycat | 362 | -28% | -53% | 12% |
| 24 hours | Not copycat | 963 | -34% | -57% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 815 | -12% | -15% | -30% | -38% | -45% | -69% |
| skip: top traders already selling | 415 | -19% | -31% | -43% | -61% | -54% | -73% |
| skip: only … top traders still holding | 361 | -37% | -49% | -41% | -70% | -34% | -84% |
| skip: coin is … min old | 314 | -3% | -8% | -9% | -19% | -24% | -47% |
| skip: liquidity only $… | 291 | -12% | -36% | -44% | -61% | -29% | -72% |
| skip: market cap $… outside range | 232 | -1% | -1% | -2% | -2% | -15% | -12% |
| skip: top traders only bought $… | 61 | -4% | -1% | +2% | -1% | -8% | -18% |
| skip: no DEX Screener price yet | 45 | - | - | - | - | - | - |
| skip: already holding it | 3 | -49% | -38% | -88% | -88% | -92% | -93% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.77 (-16.5%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
