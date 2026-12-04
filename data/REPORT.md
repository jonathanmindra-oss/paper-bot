# Paper-trading scoreboard

Updated 2026-12-04 13:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $121.61 (+21.6%) = cash $107.01 + open coins $14.60 (started $100.00)
- Closed trades: 2 | wins 1 | open 1
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | +23% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (581 FOMO alerts logged, 3 bought; 269 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 554 | -17% | -14% | 31% | +79% | -17% |
| 6 hours | 517 | -32% | -38% | 28% | -0% | -33% |
| 24 hours | 146 | -19% | -27% | 24% | - | -19% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 237 | -14% | -15% | 27% |
| 1 hour | Not trending | 317 | -19% | -14% | 34% |
| 1 hour | Graduated | 476 | -10% | -10% | 32% |
| 1 hour | Still bonding | 78 | -62% | -100% | 22% |
| 6 hours | Trending | 222 | -26% | -30% | 29% |
| 6 hours | Not trending | 295 | -37% | -46% | 28% |
| 6 hours | Graduated | 441 | -25% | -26% | 32% |
| 6 hours | Still bonding | 76 | -75% | -100% | 9% |
| 24 hours | Trending | 78 | -12% | -27% | 18% |
| 24 hours | Not trending | 68 | -27% | -28% | 31% |
| 24 hours | Graduated | 135 | -13% | -23% | 26% |
| 24 hours | Still bonding | 11 | -99% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 179 | -8% | -10% | 35% |
| 1 hour | Not copycat | 375 | -22% | -22% | 29% |
| 6 hours | Copycat | 165 | -24% | -22% | 29% |
| 6 hours | Not copycat | 352 | -36% | -46% | 28% |
| 24 hours | Copycat | 36 | -44% | -40% | 8% |
| 24 hours | Not copycat | 110 | -11% | -17% | 29% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 269 | -13% | -18% | -39% | -44% | -47% | -61% |
| skip: top traders already selling | 139 | -30% | -28% | -51% | -71% | -57% | -63% |
| skip: only … top traders still holding | 120 | -51% | -71% | -56% | -85% | -16% | -56% |
| skip: market cap $… outside range | 117 | -0% | -1% | +7% | +5% | -7% | -6% |
| skip: coin is … min old | 90 | -4% | -7% | -14% | -10% | +34% | +3% |
| skip: liquidity only $… | 89 | +8% | -35% | -44% | -60% | -59% | -65% |
| skip: top traders only bought $… | 17 | +0% | +1% | +4% | +4% | +1% | +1% |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.71 (-8.6%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
