# Paper-trading scoreboard

Updated 2026-11-30 20:35 UTC. Fake money only.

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

**Alert scorecard** (456 FOMO alerts logged, 7 bought; 229 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 395 | -17% | -39% | 25% | -18% | -17% |
| 6 hours | 287 | -34% | -78% | 17% | -94% | -33% |
| 24 hours | 157 | -42% | -70% | 11% | -48% | -42% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 114 | -9% | -26% | 25% |
| 1 hour | Not trending | 262 | -21% | -63% | 24% |
| 1 hour | Graduated | 290 | -4% | -25% | 29% |
| 1 hour | Still bonding | 89 | -60% | -100% | 9% |
| 6 hours | Trending | 85 | -28% | -69% | 15% |
| 6 hours | Not trending | 201 | -36% | -83% | 18% |
| 6 hours | Graduated | 221 | -24% | -62% | 21% |
| 6 hours | Still bonding | 66 | -65% | -100% | 5% |
| 24 hours | Trending | 42 | -38% | -61% | 10% |
| 24 hours | Not trending | 96 | -45% | -80% | 14% |
| 24 hours | Graduated | 112 | -36% | -66% | 13% |
| 24 hours | Still bonding | 29 | -70% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 116 | +32% | -20% | 31% |
| 1 hour | Not copycat | 279 | -38% | -55% | 22% |
| 6 hours | Copycat | 80 | +17% | -66% | 24% |
| 6 hours | Not copycat | 207 | -53% | -85% | 15% |
| 24 hours | Copycat | 66 | -28% | -72% | 15% |
| 24 hours | Not copycat | 91 | -52% | -67% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 229 | -18% | -16% | -32% | -33% | -32% | -25% |
| skip: only … top traders still holding | 121 | +24% | -68% | +3% | -84% | +9% | -73% |
| skip: top traders already selling | 118 | -45% | -51% | -65% | -80% | -74% | -79% |
| skip: coin is … min old | 67 | -14% | -4% | -33% | -26% | -37% | -49% |
| skip: liquidity only $… | 67 | -58% | -91% | -55% | -86% | -53% | -93% |
| skip: top traders only bought $… | 29 | -24% | -10% | +39% | -10% | -19% | -13% |
| skip: no DEX Screener price yet | 18 | - | - | - | - | - | - |
| skip: market cap $… outside range | 17 | +10% | +17% | -1% | -1% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $48.96 (-2.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
