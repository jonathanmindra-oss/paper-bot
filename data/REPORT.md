# Paper-trading scoreboard

Updated 2026-12-04 17:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $118.44 (+18.4%) = cash $95.12 + open coins $23.32 (started $100.00)
- Closed trades: 2 | wins 1 | open 2
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | +10% |
| CHAIN | 12-04 16:10 | $11.89 | -13% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (685 FOMO alerts logged, 4 bought; 301 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 646 | -19% | -15% | 30% | +45% | -19% |
| 6 hours | 549 | -32% | -34% | 28% | -0% | -32% |
| 24 hours | 245 | -27% | -37% | 20% | -95% | -27% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 278 | -17% | -15% | 26% |
| 1 hour | Not trending | 368 | -20% | -15% | 33% |
| 1 hour | Graduated | 560 | -12% | -11% | 31% |
| 1 hour | Still bonding | 86 | -64% | -100% | 20% |
| 6 hours | Trending | 234 | -26% | -27% | 27% |
| 6 hours | Not trending | 315 | -37% | -44% | 28% |
| 6 hours | Graduated | 472 | -25% | -26% | 31% |
| 6 hours | Still bonding | 77 | -76% | -100% | 9% |
| 24 hours | Trending | 118 | -16% | -32% | 16% |
| 24 hours | Not trending | 127 | -38% | -44% | 24% |
| 24 hours | Graduated | 219 | -19% | -28% | 23% |
| 24 hours | Still bonding | 26 | -95% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 207 | -10% | -11% | 33% |
| 1 hour | Not copycat | 439 | -23% | -19% | 28% |
| 6 hours | Copycat | 178 | -25% | -26% | 27% |
| 6 hours | Not copycat | 371 | -35% | -43% | 28% |
| 24 hours | Copycat | 73 | -42% | -42% | 12% |
| 24 hours | Not copycat | 172 | -21% | -32% | 24% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 301 | -12% | -18% | -38% | -41% | -41% | -62% |
| skip: top traders already selling | 160 | -31% | -29% | -52% | -71% | -64% | -75% |
| skip: only … top traders still holding | 141 | -49% | -58% | -55% | -80% | -37% | -68% |
| skip: market cap $… outside range | 130 | -1% | -1% | +4% | +2% | -8% | -7% |
| skip: liquidity only $… | 111 | -3% | -41% | -44% | -59% | -64% | -68% |
| skip: coin is … min old | 106 | -6% | -7% | -13% | -9% | +22% | -34% |
| skip: top traders only bought $… | 18 | -0% | -0% | +4% | +4% | -7% | -16% |
| skip: no DEX Screener price yet | 11 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -88% | -88% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $44.56 (-10.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
