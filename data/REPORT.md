# Paper-trading scoreboard

Updated 2026-12-04 16:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $120.67 (+20.7%) = cash $107.01 + open coins $13.66 (started $100.00)
- Closed trades: 2 | wins 1 | open 1
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | +15% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (662 FOMO alerts logged, 3 bought; 293 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 613 | -18% | -15% | 30% | +54% | -18% |
| 6 hours | 541 | -32% | -35% | 28% | -0% | -32% |
| 24 hours | 211 | -28% | -31% | 21% | -95% | -28% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 260 | -15% | -15% | 27% |
| 1 hour | Not trending | 353 | -20% | -15% | 33% |
| 1 hour | Graduated | 531 | -11% | -11% | 32% |
| 1 hour | Still bonding | 82 | -63% | -100% | 21% |
| 6 hours | Trending | 228 | -26% | -29% | 28% |
| 6 hours | Not trending | 313 | -37% | -44% | 28% |
| 6 hours | Graduated | 464 | -25% | -27% | 31% |
| 6 hours | Still bonding | 77 | -76% | -100% | 9% |
| 24 hours | Trending | 103 | -22% | -31% | 14% |
| 24 hours | Not trending | 108 | -34% | -31% | 29% |
| 24 hours | Graduated | 190 | -20% | -25% | 24% |
| 24 hours | Still bonding | 21 | -99% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 199 | -10% | -11% | 33% |
| 1 hour | Not copycat | 414 | -22% | -19% | 29% |
| 6 hours | Copycat | 178 | -25% | -26% | 27% |
| 6 hours | Not copycat | 363 | -36% | -45% | 28% |
| 24 hours | Copycat | 61 | -40% | -35% | 13% |
| 24 hours | Not copycat | 150 | -23% | -26% | 25% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 293 | -11% | -18% | -37% | -41% | -36% | -42% |
| skip: top traders already selling | 156 | -31% | -30% | -52% | -71% | -64% | -89% |
| skip: only … top traders still holding | 137 | -49% | -57% | -55% | -82% | -28% | -77% |
| skip: market cap $… outside range | 129 | -1% | -2% | +4% | +4% | -8% | -7% |
| skip: liquidity only $… | 107 | +2% | -40% | -44% | -59% | -65% | -70% |
| skip: coin is … min old | 99 | -3% | -6% | -13% | -9% | +15% | -32% |
| skip: top traders only bought $… | 18 | -0% | -0% | +4% | +4% | +1% | +1% |
| skip: no DEX Screener price yet | 10 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | -95% | -95% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $44.98 (-10.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
