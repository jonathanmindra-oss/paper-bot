# Paper-trading scoreboard

Updated 2026-12-08 00:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $88.79 (-11.2%) = cash $69.88 + open coins $18.91 (started $100.00)
- Closed trades: 8 | wins 1 | open 2
- Profit: -$12.66 | average win +$24.45 | average loss -$5.30
- Profit without the single best trade: -$37.11
- How trades ended: stop loss 7, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $8.73 | +12% |
| XStrategy | 12-08 00:30 | $8.73 | +5% |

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

**Alert scorecard** (1832 FOMO alerts logged, 10 bought; 850 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1697 | -15% | -15% | 30% | -11% | -15% |
| 6 hours | 1582 | -28% | -32% | 24% | -54% | -28% |
| 24 hours | 1386 | -29% | -56% | 17% | -79% | -29% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 726 | -11% | -15% | 29% |
| 1 hour | Not trending | 970 | -19% | -15% | 31% |
| 1 hour | Graduated | 1463 | -9% | -11% | 33% |
| 1 hour | Still bonding | 234 | -59% | -100% | 15% |
| 6 hours | Trending | 673 | -21% | -30% | 23% |
| 6 hours | Not trending | 908 | -34% | -35% | 24% |
| 6 hours | Graduated | 1366 | -24% | -27% | 26% |
| 6 hours | Still bonding | 216 | -56% | -100% | 10% |
| 24 hours | Trending | 588 | -16% | -53% | 17% |
| 24 hours | Not trending | 797 | -39% | -59% | 17% |
| 24 hours | Graduated | 1208 | -27% | -50% | 18% |
| 24 hours | Still bonding | 178 | -43% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 467 | -2% | -11% | 36% |
| 1 hour | Not copycat | 1230 | -21% | -18% | 28% |
| 6 hours | Copycat | 430 | -14% | -22% | 30% |
| 6 hours | Not copycat | 1152 | -34% | -36% | 21% |
| 24 hours | Copycat | 379 | -14% | -52% | 14% |
| 24 hours | Not copycat | 1007 | -35% | -60% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 850 | -12% | -15% | -31% | -37% | -45% | -71% |
| skip: top traders already selling | 444 | -20% | -30% | -41% | -61% | -42% | -73% |
| skip: only … top traders still holding | 387 | -35% | -48% | -41% | -70% | -35% | -83% |
| skip: coin is … min old | 321 | -3% | -8% | -9% | -17% | -25% | -48% |
| skip: liquidity only $… | 317 | -14% | -36% | -44% | -59% | -24% | -72% |
| skip: market cap $… outside range | 236 | -1% | -1% | -2% | -1% | -15% | -12% |
| skip: top traders only bought $… | 63 | -4% | -1% | -0% | -3% | -8% | -18% |
| skip: no DEX Screener price yet | 48 | - | - | - | - | - | - |
| skip: already holding it | 3 | -49% | -38% | -88% | -88% | -92% | -93% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.27 (-17.5%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
