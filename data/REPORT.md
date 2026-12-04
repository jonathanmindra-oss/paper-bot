# Paper-trading scoreboard

Updated 2026-12-04 18:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $117.13 (+17.1%) = cash $95.12 + open coins $22.01 (started $100.00)
- Closed trades: 2 | wins 1 | open 2
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | +1% |
| CHAIN | 12-04 16:10 | $11.89 | -15% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (691 FOMO alerts logged, 4 bought; 301 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 653 | -19% | -15% | 30% | +45% | -19% |
| 6 hours | 551 | -32% | -34% | 28% | -0% | -32% |
| 24 hours | 253 | -28% | -39% | 20% | -95% | -28% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 280 | -16% | -15% | 26% |
| 1 hour | Not trending | 373 | -21% | -15% | 33% |
| 1 hour | Graduated | 565 | -12% | -11% | 32% |
| 1 hour | Still bonding | 88 | -64% | -100% | 19% |
| 6 hours | Trending | 235 | -26% | -26% | 27% |
| 6 hours | Not trending | 316 | -36% | -43% | 28% |
| 6 hours | Graduated | 474 | -25% | -26% | 31% |
| 6 hours | Still bonding | 77 | -76% | -100% | 9% |
| 24 hours | Trending | 122 | -17% | -34% | 16% |
| 24 hours | Not trending | 131 | -38% | -44% | 24% |
| 24 hours | Graduated | 226 | -20% | -29% | 23% |
| 24 hours | Still bonding | 27 | -95% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 209 | -10% | -11% | 33% |
| 1 hour | Not copycat | 444 | -23% | -19% | 28% |
| 6 hours | Copycat | 178 | -25% | -26% | 27% |
| 6 hours | Not copycat | 373 | -35% | -42% | 28% |
| 24 hours | Copycat | 79 | -44% | -48% | 11% |
| 24 hours | Not copycat | 174 | -21% | -32% | 24% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 301 | -12% | -18% | -38% | -41% | -43% | -66% |
| skip: top traders already selling | 161 | -31% | -29% | -52% | -71% | -62% | -73% |
| skip: only … top traders still holding | 142 | -49% | -57% | -55% | -80% | -40% | -76% |
| skip: market cap $… outside range | 130 | -1% | -1% | +4% | +2% | -9% | -7% |
| skip: liquidity only $… | 114 | -4% | -41% | -42% | -59% | -64% | -68% |
| skip: coin is … min old | 107 | -5% | -7% | -13% | -9% | +19% | -35% |
| skip: top traders only bought $… | 18 | -0% | -0% | +4% | +4% | -7% | -16% |
| skip: no DEX Screener price yet | 11 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -88% | -88% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $44.34 (-11.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
