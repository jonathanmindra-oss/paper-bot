# Paper-trading scoreboard

Updated 2026-11-30 22:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.12 (-29.8%) = cash $31.31 + open coins $3.81 (started $50.00)
- Closed trades: 6 | wins 1 | open 1
- Profit: -$13.69 | average win +$5.09 | average loss -$3.76
- Profit without the single best trade: -$18.78
- How trades ended: stop loss 5, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -23% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |

**Alert scorecard** (491 FOMO alerts logged, 7 bought; 248 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 409 | -17% | -38% | 25% | -18% | -17% |
| 6 hours | 317 | -34% | -80% | 18% | -96% | -33% |
| 24 hours | 178 | -44% | -70% | 12% | -48% | -44% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 120 | -9% | -28% | 24% |
| 1 hour | Not trending | 270 | -21% | -60% | 24% |
| 1 hour | Graduated | 299 | -5% | -27% | 28% |
| 1 hour | Still bonding | 94 | -56% | -100% | 12% |
| 6 hours | Trending | 96 | -22% | -55% | 20% |
| 6 hours | Not trending | 220 | -39% | -85% | 18% |
| 6 hours | Graduated | 248 | -25% | -64% | 22% |
| 6 hours | Still bonding | 69 | -67% | -100% | 4% |
| 24 hours | Trending | 52 | -43% | -64% | 10% |
| 24 hours | Not trending | 107 | -46% | -79% | 14% |
| 24 hours | Graduated | 129 | -38% | -65% | 14% |
| 24 hours | Still bonding | 33 | -73% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 122 | +30% | -20% | 31% |
| 1 hour | Not copycat | 287 | -38% | -55% | 22% |
| 6 hours | Copycat | 96 | -2% | -76% | 20% |
| 6 hours | Not copycat | 221 | -48% | -84% | 18% |
| 24 hours | Copycat | 72 | -32% | -72% | 14% |
| 24 hours | Not copycat | 106 | -52% | -67% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 248 | -16% | -15% | -28% | -25% | -41% | -47% |
| skip: top traders already selling | 131 | -45% | -51% | -65% | -80% | -75% | -80% |
| skip: only … top traders still holding | 124 | +24% | -65% | +6% | -84% | -4% | -77% |
| skip: coin is … min old | 73 | -14% | -5% | -32% | -26% | -38% | -49% |
| skip: liquidity only $… | 72 | -56% | -86% | -56% | -89% | -54% | -90% |
| skip: top traders only bought $… | 32 | -24% | -10% | +39% | -10% | -12% | -10% |
| skip: no DEX Screener price yet | 23 | - | - | - | - | - | - |
| skip: market cap $… outside range | 17 | +10% | +17% | -80% | -100% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.71 (-0.6%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
