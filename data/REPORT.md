# Paper-trading scoreboard

Updated 2026-12-01 20:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $30.92 (-38.2%) = cash $27.87 + open coins $3.05 (started $50.00)
- Closed trades: 9 | wins 1 | open 1
- Profit: -$19.03 | average win +$5.09 | average loss -$3.02
- Profit without the single best trade: -$24.12
- How trades ended: stop loss 7, take profit 1, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| DRAFT | 12-01 20:45 | $3.10 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-01 03:55 | mihao | -$1.09 | time limit (-20%) |
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |
| 12-01 20:05 | charity | -$2.11 | stop loss (-63%) |

**Alert scorecard** (796 FOMO alerts logged, 10 bought; 349 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 697 | -20% | -30% | 26% | -15% | -20% |
| 6 hours | 552 | -43% | -73% | 16% | -87% | -42% |
| 24 hours | 423 | -55% | -85% | 11% | -62% | -55% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 277 | -14% | -16% | 28% |
| 1 hour | Not trending | 401 | -24% | -43% | 24% |
| 1 hour | Graduated | 559 | -11% | -18% | 29% |
| 1 hour | Still bonding | 122 | -62% | -100% | 11% |
| 6 hours | Trending | 191 | -39% | -64% | 15% |
| 6 hours | Not trending | 360 | -45% | -79% | 17% |
| 6 hours | Graduated | 439 | -36% | -64% | 19% |
| 6 hours | Still bonding | 113 | -68% | -100% | 5% |
| 24 hours | Trending | 120 | -43% | -75% | 14% |
| 24 hours | Not trending | 284 | -62% | -92% | 10% |
| 24 hours | Graduated | 310 | -49% | -80% | 12% |
| 24 hours | Still bonding | 97 | -79% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 185 | +13% | -20% | 30% |
| 1 hour | Not copycat | 512 | -32% | -33% | 24% |
| 6 hours | Copycat | 144 | -23% | -76% | 19% |
| 6 hours | Not copycat | 408 | -50% | -73% | 15% |
| 24 hours | Copycat | 129 | -54% | -86% | 12% |
| 24 hours | Not copycat | 294 | -56% | -84% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 349 | -16% | -15% | -33% | -39% | -36% | -56% |
| skip: top traders already selling | 223 | -38% | -50% | -63% | -78% | -81% | -88% |
| skip: only … top traders still holding | 176 | +4% | -56% | -12% | -82% | -33% | -87% |
| skip: coin is … min old | 122 | -10% | -8% | -38% | -37% | -39% | -45% |
| skip: liquidity only $… | 109 | -49% | -50% | -54% | -83% | -65% | -92% |
| skip: market cap $… outside range | 75 | +4% | +1% | -42% | -24% | -50% | -100% |
| skip: top traders only bought $… | 36 | -24% | -10% | -41% | -100% | -57% | -95% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $51.05 (+2.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
