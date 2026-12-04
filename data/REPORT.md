# Paper-trading scoreboard

Updated 2026-12-04 21:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $109.21 (+9.2%) = cash $100.25 + open coins $8.96 (started $100.00)
- Closed trades: 3 | wins 1 | open 1
- Profit: +$12.14 | average win +$24.45 | average loss -$6.15
- Profit without the single best trade: -$12.31
- How trades ended: stop loss 2, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | -24% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |

**Alert scorecard** (741 FOMO alerts logged, 4 bought; 314 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 698 | -18% | -14% | 31% | +45% | -18% |
| 6 hours | 615 | -33% | -38% | 25% | -2% | -33% |
| 24 hours | 315 | -30% | -43% | 21% | -95% | -30% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 297 | -16% | -15% | 26% |
| 1 hour | Not trending | 401 | -20% | -14% | 34% |
| 1 hour | Graduated | 605 | -11% | -10% | 32% |
| 1 hour | Still bonding | 93 | -65% | -100% | 19% |
| 6 hours | Trending | 261 | -26% | -27% | 25% |
| 6 hours | Not trending | 354 | -39% | -46% | 25% |
| 6 hours | Graduated | 533 | -27% | -31% | 28% |
| 6 hours | Still bonding | 82 | -77% | -100% | 9% |
| 24 hours | Trending | 148 | -23% | -38% | 16% |
| 24 hours | Not trending | 167 | -37% | -46% | 26% |
| 24 hours | Graduated | 275 | -24% | -36% | 22% |
| 24 hours | Still bonding | 40 | -74% | -100% | 15% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 219 | -9% | -11% | 35% |
| 1 hour | Not copycat | 479 | -22% | -18% | 29% |
| 6 hours | Copycat | 201 | -26% | -32% | 25% |
| 6 hours | Not copycat | 414 | -37% | -44% | 25% |
| 24 hours | Copycat | 101 | -40% | -42% | 16% |
| 24 hours | Not copycat | 214 | -25% | -43% | 24% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 314 | -14% | -19% | -37% | -39% | -44% | -68% |
| skip: top traders already selling | 173 | -30% | -28% | -54% | -71% | -65% | -90% |
| skip: only … top traders still holding | 148 | -49% | -57% | -56% | -80% | -44% | -80% |
| skip: market cap $… outside range | 142 | -0% | -1% | +1% | +0% | -8% | -7% |
| skip: liquidity only $… | 122 | -6% | -40% | -46% | -63% | -68% | -71% |
| skip: coin is … min old | 117 | -2% | -6% | -9% | -10% | +15% | -39% |
| skip: top traders only bought $… | 20 | +3% | -0% | +1% | +4% | -10% | -16% |
| skip: no DEX Screener price yet | 11 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -88% | -88% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $43.20 (-13.6%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
