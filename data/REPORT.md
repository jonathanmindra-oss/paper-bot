# Paper-trading scoreboard

Updated 2026-11-30 17:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $34.99 (-30.0%) = cash $31.31 + open coins $3.68 (started $50.00)
- Closed trades: 6 | wins 1 | open 1
- Profit: -$13.69 | average win +$5.09 | average loss -$3.76
- Profit without the single best trade: -$18.78
- How trades ended: stop loss 5, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -26% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |

**Alert scorecard** (413 FOMO alerts logged, 7 bought; 205 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 349 | -13% | -36% | 26% | -18% | -13% |
| 6 hours | 267 | -30% | -77% | 19% | -94% | -29% |
| 24 hours | 82 | -61% | -72% | 5% | -48% | -62% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 104 | -5% | -26% | 26% |
| 1 hour | Not trending | 226 | -16% | -60% | 25% |
| 1 hour | Graduated | 258 | +1% | -22% | 30% |
| 1 hour | Still bonding | 75 | -59% | -100% | 8% |
| 6 hours | Trending | 85 | -28% | -69% | 15% |
| 6 hours | Not trending | 181 | -31% | -80% | 20% |
| 6 hours | Graduated | 204 | -19% | -55% | 23% |
| 6 hours | Still bonding | 63 | -64% | -100% | 5% |
| 24 hours | Trending | 15 | -60% | -66% | 7% |
| 24 hours | Not trending | 49 | -72% | -90% | 4% |
| 24 hours | Graduated | 51 | -60% | -68% | 6% |
| 24 hours | Still bonding | 15 | -93% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 100 | +49% | -12% | 35% |
| 1 hour | Not copycat | 249 | -38% | -59% | 22% |
| 6 hours | Copycat | 80 | +17% | -66% | 24% |
| 6 hours | Not copycat | 187 | -50% | -84% | 17% |
| 24 hours | Copycat | 23 | -69% | -89% | 4% |
| 24 hours | Not copycat | 59 | -59% | -67% | 5% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 205 | -15% | -12% | -35% | -31% | -32% | -18% |
| skip: only … top traders still holding | 116 | +30% | -67% | +7% | -84% | -75% | -81% |
| skip: top traders already selling | 102 | -46% | -51% | -64% | -80% | -73% | -81% |
| skip: coin is … min old | 64 | -14% | -4% | -22% | -23% | -25% | -45% |
| skip: liquidity only $… | 62 | -57% | -92% | -57% | -93% | -77% | -97% |
| skip: top traders only bought $… | 25 | +29% | +1% | +39% | -10% | -25% | -17% |
| skip: market cap $… outside range | 15 | +15% | +17% | -1% | -1% | - | - |
| skip: no DEX Screener price yet | 10 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.50 (-1.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
