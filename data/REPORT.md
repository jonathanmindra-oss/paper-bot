# Paper-trading scoreboard

Updated 2026-12-04 20:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $107.49 (+7.5%) = cash $100.25 + open coins $7.24 (started $100.00)
- Closed trades: 3 | wins 1 | open 1
- Profit: +$12.14 | average win +$24.45 | average loss -$6.15
- Profit without the single best trade: -$12.31
- How trades ended: stop loss 2, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | -39% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |

**Alert scorecard** (734 FOMO alerts logged, 4 bought; 313 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 691 | -19% | -15% | 30% | +45% | -19% |
| 6 hours | 598 | -33% | -37% | 26% | -2% | -33% |
| 24 hours | 304 | -29% | -42% | 22% | -95% | -29% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 292 | -17% | -16% | 26% |
| 1 hour | Not trending | 399 | -20% | -15% | 33% |
| 1 hour | Graduated | 598 | -12% | -10% | 32% |
| 1 hour | Still bonding | 93 | -65% | -100% | 19% |
| 6 hours | Trending | 256 | -27% | -27% | 25% |
| 6 hours | Not trending | 342 | -38% | -46% | 26% |
| 6 hours | Graduated | 517 | -26% | -30% | 28% |
| 6 hours | Still bonding | 81 | -76% | -100% | 9% |
| 24 hours | Trending | 142 | -21% | -37% | 17% |
| 24 hours | Not trending | 162 | -35% | -45% | 26% |
| 24 hours | Graduated | 268 | -22% | -33% | 22% |
| 24 hours | Still bonding | 36 | -76% | -100% | 17% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 215 | -11% | -11% | 34% |
| 1 hour | Not copycat | 476 | -22% | -19% | 28% |
| 6 hours | Copycat | 189 | -26% | -31% | 26% |
| 6 hours | Not copycat | 409 | -37% | -44% | 26% |
| 24 hours | Copycat | 99 | -40% | -44% | 16% |
| 24 hours | Not copycat | 205 | -23% | -40% | 24% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 313 | -14% | -19% | -37% | -39% | -43% | -68% |
| skip: top traders already selling | 172 | -30% | -28% | -53% | -72% | -64% | -75% |
| skip: only … top traders still holding | 147 | -49% | -57% | -56% | -81% | -41% | -78% |
| skip: market cap $… outside range | 140 | -0% | -1% | +1% | +0% | -8% | -7% |
| skip: liquidity only $… | 122 | -6% | -41% | -46% | -60% | -67% | -71% |
| skip: coin is … min old | 114 | -5% | -7% | -12% | -11% | +16% | -37% |
| skip: top traders only bought $… | 20 | +3% | +1% | +1% | +4% | -21% | -20% |
| skip: no DEX Screener price yet | 11 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -88% | -88% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $43.09 (-13.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
