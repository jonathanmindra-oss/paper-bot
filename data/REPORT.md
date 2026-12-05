# Paper-trading scoreboard

Updated 2026-12-05 11:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $95.59 (-4.4%) = cash $95.59 + open coins $0.00 (started $100.00)
- Closed trades: 6 | wins 1 | open 0
- Profit: -$4.41 | average win +$24.45 | average loss -$5.77
- Profit without the single best trade: -$28.86
- How trades ended: stop loss 5, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |

**Alert scorecard** (1036 FOMO alerts logged, 6 bought; 472 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 978 | -16% | -12% | 32% | +3% | -16% |
| 6 hours | 937 | -31% | -31% | 25% | -42% | -31% |
| 24 hours | 549 | -30% | -55% | 18% | -81% | -30% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 416 | -14% | -14% | 29% |
| 1 hour | Not trending | 562 | -18% | -10% | 34% |
| 1 hour | Graduated | 862 | -10% | -10% | 33% |
| 1 hour | Still bonding | 116 | -59% | -100% | 20% |
| 6 hours | Trending | 397 | -26% | -29% | 23% |
| 6 hours | Not trending | 540 | -35% | -34% | 26% |
| 6 hours | Graduated | 824 | -26% | -25% | 27% |
| 6 hours | Still bonding | 113 | -74% | -100% | 9% |
| 24 hours | Trending | 234 | -10% | -52% | 17% |
| 24 hours | Not trending | 315 | -46% | -60% | 18% |
| 24 hours | Graduated | 472 | -24% | -53% | 19% |
| 24 hours | Still bonding | 77 | -70% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 313 | -10% | -11% | 35% |
| 1 hour | Not copycat | 665 | -19% | -13% | 31% |
| 6 hours | Copycat | 305 | -23% | -28% | 25% |
| 6 hours | Not copycat | 632 | -36% | -33% | 24% |
| 24 hours | Copycat | 178 | -25% | -53% | 12% |
| 24 hours | Not copycat | 371 | -33% | -58% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 472 | -11% | -17% | -32% | -35% | -44% | -80% |
| skip: top traders already selling | 251 | -26% | -29% | -46% | -57% | -62% | -75% |
| skip: only … top traders still holding | 195 | -44% | -48% | -54% | -70% | -50% | -88% |
| skip: coin is … min old | 186 | +1% | -6% | -5% | -10% | +2% | -45% |
| skip: market cap $… outside range | 184 | -1% | -1% | -1% | -3% | -16% | -13% |
| skip: liquidity only $… | 163 | -10% | -38% | -48% | -61% | -4% | -72% |
| skip: top traders only bought $… | 31 | -3% | -3% | -7% | -5% | -28% | -24% |
| skip: no DEX Screener price yet | 15 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $39.63 (-20.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
