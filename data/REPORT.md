# Paper-trading scoreboard

Updated 2026-11-30 22:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.18 (-29.6%) = cash $27.68 + open coins $7.50 (started $50.00)
- Closed trades: 6 | wins 1 | open 2
- Profit: -$13.69 | average win +$5.09 | average loss -$3.76
- Profit without the single best trade: -$18.78
- How trades ended: stop loss 5, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -21% |
| 🟢 | 11-30 22:40 | $3.63 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |

**Alert scorecard** (506 FOMO alerts logged, 8 bought; 250 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 415 | -17% | -38% | 25% | -18% | -17% |
| 6 hours | 325 | -35% | -81% | 18% | -96% | -35% |
| 24 hours | 191 | -46% | -71% | 11% | -48% | -46% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 125 | -10% | -27% | 24% |
| 1 hour | Not trending | 271 | -21% | -60% | 24% |
| 1 hour | Graduated | 304 | -6% | -26% | 28% |
| 1 hour | Still bonding | 95 | -55% | -100% | 13% |
| 6 hours | Trending | 97 | -23% | -54% | 20% |
| 6 hours | Not trending | 227 | -41% | -86% | 17% |
| 6 hours | Graduated | 253 | -26% | -66% | 22% |
| 6 hours | Still bonding | 72 | -68% | -100% | 4% |
| 24 hours | Trending | 61 | -48% | -68% | 8% |
| 24 hours | Not trending | 111 | -47% | -79% | 14% |
| 24 hours | Graduated | 140 | -40% | -66% | 13% |
| 24 hours | Still bonding | 35 | -75% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 122 | +30% | -20% | 31% |
| 1 hour | Not copycat | 293 | -37% | -52% | 22% |
| 6 hours | Copycat | 100 | -6% | -76% | 19% |
| 6 hours | Not copycat | 225 | -48% | -84% | 17% |
| 24 hours | Copycat | 80 | -37% | -78% | 12% |
| 24 hours | Not copycat | 111 | -52% | -67% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 250 | -16% | -14% | -28% | -24% | -41% | -50% |
| skip: top traders already selling | 140 | -44% | -50% | -65% | -80% | -76% | -84% |
| skip: only … top traders still holding | 126 | +24% | -64% | +5% | -84% | -10% | -78% |
| skip: liquidity only $… | 74 | -55% | -75% | -57% | -93% | -54% | -90% |
| skip: coin is … min old | 73 | -14% | -5% | -32% | -26% | -38% | -46% |
| skip: top traders only bought $… | 32 | -24% | -10% | +16% | -13% | -12% | -10% |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: market cap $… outside range | 17 | +10% | +17% | -83% | -100% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.76 (-0.5%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
