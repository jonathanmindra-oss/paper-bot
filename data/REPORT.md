# Paper-trading scoreboard

Updated 2026-11-30 17:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.04 (-29.9%) = cash $31.31 + open coins $3.73 (started $50.00)
- Closed trades: 6 | wins 1 | open 1
- Profit: -$13.69 | average win +$5.09 | average loss -$3.76
- Profit without the single best trade: -$18.78
- How trades ended: stop loss 5, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -25% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |

**Alert scorecard** (402 FOMO alerts logged, 7 bought; 203 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 342 | -12% | -36% | 25% | -18% | -12% |
| 6 hours | 267 | -30% | -77% | 19% | -94% | -29% |
| 24 hours | 70 | -60% | -72% | 4% | -48% | -61% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 103 | -5% | -26% | 26% |
| 1 hour | Not trending | 220 | -16% | -60% | 24% |
| 1 hour | Graduated | 254 | +1% | -23% | 30% |
| 1 hour | Still bonding | 72 | -58% | -100% | 8% |
| 6 hours | Trending | 85 | -28% | -69% | 15% |
| 6 hours | Not trending | 181 | -31% | -80% | 20% |
| 6 hours | Graduated | 204 | -19% | -55% | 23% |
| 6 hours | Still bonding | 63 | -64% | -100% | 5% |
| 24 hours | Trending | 13 | -59% | -64% | 8% |
| 24 hours | Not trending | 39 | -73% | -90% | 3% |
| 24 hours | Graduated | 41 | -60% | -70% | 5% |
| 24 hours | Still bonding | 13 | -92% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 97 | +50% | -14% | 33% |
| 1 hour | Not copycat | 245 | -37% | -55% | 22% |
| 6 hours | Copycat | 80 | +17% | -66% | 24% |
| 6 hours | Not copycat | 187 | -50% | -84% | 17% |
| 24 hours | Copycat | 19 | -71% | -79% | 0% |
| 24 hours | Not copycat | 51 | -56% | -67% | 6% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 203 | -16% | -12% | -35% | -33% | -27% | -17% |
| skip: only … top traders still holding | 113 | +32% | -67% | +7% | -84% | -75% | -81% |
| skip: top traders already selling | 100 | -46% | -51% | -64% | -80% | -75% | -79% |
| skip: coin is … min old | 64 | -14% | -4% | -22% | -23% | -9% | -12% |
| skip: liquidity only $… | 62 | -56% | -78% | -57% | -93% | -74% | -96% |
| skip: top traders only bought $… | 21 | +31% | -0% | +39% | -10% | -25% | -17% |
| skip: market cap $… outside range | 13 | +14% | +17% | -1% | -1% | - | - |
| skip: no DEX Screener price yet | 10 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.67 (-0.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
