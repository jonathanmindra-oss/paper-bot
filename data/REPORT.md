# Paper-trading scoreboard

Updated 2026-12-01 21:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $29.48 (-41.0%) = cash $29.48 + open coins $0.00 (started $50.00)
- Closed trades: 10 | wins 1 | open 0
- Profit: -$20.52 | average win +$5.09 | average loss -$2.85
- Profit without the single best trade: -$25.61
- How trades ended: stop loss 8, take profit 1, time limit 1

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
| 12-01 20:50 | DRAFT | -$1.49 | stop loss (-47%) |

**Alert scorecard** (803 FOMO alerts logged, 10 bought; 355 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 702 | -20% | -29% | 26% | -25% | -20% |
| 6 hours | 561 | -42% | -73% | 17% | -87% | -42% |
| 24 hours | 428 | -56% | -85% | 11% | -62% | -55% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 281 | -14% | -15% | 28% |
| 1 hour | Not trending | 402 | -24% | -43% | 24% |
| 1 hour | Graduated | 564 | -11% | -17% | 29% |
| 1 hour | Still bonding | 122 | -62% | -100% | 11% |
| 6 hours | Trending | 197 | -37% | -62% | 17% |
| 6 hours | Not trending | 363 | -45% | -79% | 17% |
| 6 hours | Graduated | 448 | -35% | -63% | 20% |
| 6 hours | Still bonding | 113 | -68% | -100% | 5% |
| 24 hours | Trending | 122 | -44% | -75% | 14% |
| 24 hours | Not trending | 287 | -62% | -92% | 10% |
| 24 hours | Graduated | 313 | -49% | -80% | 12% |
| 24 hours | Still bonding | 99 | -79% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 187 | +13% | -20% | 30% |
| 1 hour | Not copycat | 515 | -32% | -33% | 24% |
| 6 hours | Copycat | 145 | -22% | -76% | 19% |
| 6 hours | Not copycat | 416 | -49% | -73% | 16% |
| 24 hours | Copycat | 129 | -54% | -86% | 12% |
| 24 hours | Not copycat | 299 | -56% | -83% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 355 | -16% | -15% | -33% | -39% | -37% | -60% |
| skip: top traders already selling | 225 | -38% | -50% | -63% | -78% | -81% | -88% |
| skip: only … top traders still holding | 176 | +4% | -56% | -12% | -81% | -33% | -86% |
| skip: coin is … min old | 123 | -10% | -8% | -37% | -36% | -40% | -46% |
| skip: liquidity only $… | 110 | -49% | -50% | -54% | -83% | -65% | -91% |
| skip: market cap $… outside range | 78 | +3% | +1% | -36% | -12% | -50% | -100% |
| skip: top traders only bought $… | 36 | -24% | -10% | -41% | -100% | -57% | -95% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.85 (+1.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
