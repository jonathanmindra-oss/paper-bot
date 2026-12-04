# Paper-trading scoreboard

Updated 2026-12-04 16:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $117.81 (+17.8%) = cash $95.12 + open coins $22.69 (started $100.00)
- Closed trades: 2 | wins 1 | open 2
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | +7% |
| CHAIN | 12-04 16:10 | $11.89 | -15% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (674 FOMO alerts logged, 4 bought; 298 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 634 | -18% | -15% | 30% | +54% | -19% |
| 6 hours | 544 | -32% | -35% | 28% | -0% | -32% |
| 24 hours | 225 | -24% | -31% | 22% | -95% | -24% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 271 | -16% | -15% | 26% |
| 1 hour | Not trending | 363 | -20% | -14% | 34% |
| 1 hour | Graduated | 551 | -12% | -11% | 32% |
| 1 hour | Still bonding | 83 | -63% | -100% | 20% |
| 6 hours | Trending | 229 | -26% | -27% | 28% |
| 6 hours | Not trending | 315 | -37% | -44% | 28% |
| 6 hours | Graduated | 467 | -25% | -26% | 31% |
| 6 hours | Still bonding | 77 | -76% | -100% | 9% |
| 24 hours | Trending | 109 | -14% | -28% | 17% |
| 24 hours | Not trending | 116 | -34% | -34% | 27% |
| 24 hours | Graduated | 204 | -17% | -25% | 24% |
| 24 hours | Still bonding | 21 | -99% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 206 | -10% | -11% | 33% |
| 1 hour | Not copycat | 428 | -22% | -19% | 29% |
| 6 hours | Copycat | 178 | -25% | -26% | 27% |
| 6 hours | Not copycat | 366 | -35% | -45% | 28% |
| 24 hours | Copycat | 64 | -39% | -34% | 14% |
| 24 hours | Not copycat | 161 | -19% | -26% | 25% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 298 | -12% | -18% | -37% | -40% | -39% | -60% |
| skip: top traders already selling | 158 | -31% | -29% | -52% | -71% | -64% | -89% |
| skip: only … top traders still holding | 139 | -49% | -57% | -55% | -82% | -32% | -56% |
| skip: market cap $… outside range | 130 | -1% | -1% | +4% | +3% | -8% | -7% |
| skip: liquidity only $… | 109 | -2% | -41% | -44% | -59% | -65% | -70% |
| skip: coin is … min old | 101 | -4% | -6% | -13% | -9% | +31% | -25% |
| skip: top traders only bought $… | 18 | -0% | -0% | +4% | +4% | -7% | -16% |
| skip: no DEX Screener price yet | 11 | - | - | - | - | - | - |
| skip: already holding it | 2 | -38% | -38% | -88% | -88% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $44.84 (-10.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
