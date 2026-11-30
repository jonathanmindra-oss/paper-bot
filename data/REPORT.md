# Paper-trading scoreboard

Updated 2026-11-30 10:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.39 (-21.2%) = cash $35.33 + open coins $4.06 (started $50.00)
- Closed trades: 5 | wins 1 | open 1
- Profit: -$9.67 | average win +$5.09 | average loss -$3.69
- Profit without the single best trade: -$14.76
- How trades ended: stop loss 4, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -18% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |

**Alert scorecard** (310 FOMO alerts logged, 6 bought; 156 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 288 | -6% | -34% | 24% | -1% | -6% |
| 6 hours | 217 | -22% | -69% | 21% | -94% | -21% |
| 24 hours | 60 | -56% | -68% | 5% | -48% | -57% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 92 | -1% | -25% | 25% |
| 1 hour | Not trending | 177 | -7% | -53% | 22% |
| 1 hour | Graduated | 209 | +9% | -22% | 27% |
| 1 hour | Still bonding | 63 | -53% | -100% | 10% |
| 6 hours | Trending | 74 | -26% | -69% | 15% |
| 6 hours | Not trending | 142 | -20% | -71% | 24% |
| 6 hours | Graduated | 174 | -12% | -47% | 25% |
| 6 hours | Still bonding | 43 | -62% | -100% | 5% |
| 24 hours | Trending | 10 | -55% | -46% | 10% |
| 24 hours | Not trending | 32 | -70% | -90% | 3% |
| 24 hours | Graduated | 32 | -54% | -65% | 6% |
| 24 hours | Still bonding | 12 | -91% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 80 | +61% | -21% | 24% |
| 1 hour | Not copycat | 208 | -32% | -50% | 24% |
| 6 hours | Copycat | 79 | +17% | -69% | 23% |
| 6 hours | Not copycat | 138 | -45% | -76% | 20% |
| 24 hours | Copycat | 17 | -68% | -79% | 0% |
| 24 hours | Not copycat | 43 | -52% | -65% | 7% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 156 | -20% | -15% | -44% | -45% | -13% | -15% |
| skip: only … top traders still holding | 90 | +50% | -60% | +48% | -81% | -71% | -73% |
| skip: top traders already selling | 90 | -44% | -50% | -65% | -80% | -74% | -79% |
| skip: liquidity only $… | 52 | -57% | -92% | -55% | -84% | -72% | -93% |
| skip: coin is … min old | 50 | -5% | -4% | -23% | -24% | -2% | -11% |
| skip: top traders only bought $… | 13 | +31% | -0% | -4% | -10% | -25% | -17% |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.77 (-0.5%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
