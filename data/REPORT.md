# Paper-trading scoreboard

Updated 2026-11-30 21:50 UTC. Fake money only.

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

**Alert scorecard** (481 FOMO alerts logged, 7 bought; 248 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 406 | -18% | -39% | 24% | -18% | -18% |
| 6 hours | 309 | -32% | -78% | 19% | -96% | -32% |
| 24 hours | 171 | -43% | -70% | 12% | -48% | -43% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 119 | -9% | -29% | 24% |
| 1 hour | Not trending | 268 | -22% | -61% | 24% |
| 1 hour | Graduated | 298 | -5% | -26% | 28% |
| 1 hour | Still bonding | 92 | -59% | -100% | 10% |
| 6 hours | Trending | 95 | -22% | -52% | 20% |
| 6 hours | Not trending | 213 | -37% | -84% | 18% |
| 6 hours | Graduated | 241 | -23% | -61% | 23% |
| 6 hours | Still bonding | 68 | -66% | -100% | 4% |
| 24 hours | Trending | 46 | -41% | -62% | 9% |
| 24 hours | Not trending | 106 | -46% | -79% | 14% |
| 24 hours | Graduated | 123 | -36% | -65% | 14% |
| 24 hours | Still bonding | 32 | -72% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 122 | +30% | -20% | 31% |
| 1 hour | Not copycat | 284 | -38% | -56% | 21% |
| 6 hours | Copycat | 89 | +5% | -71% | 21% |
| 6 hours | Not copycat | 220 | -47% | -84% | 18% |
| 24 hours | Copycat | 69 | -30% | -72% | 14% |
| 24 hours | Not copycat | 102 | -52% | -67% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 248 | -15% | -15% | -29% | -28% | -44% | -47% |
| skip: top traders already selling | 126 | -45% | -51% | -65% | -80% | -74% | -79% |
| skip: only … top traders still holding | 124 | +23% | -67% | +10% | -83% | -2% | -76% |
| skip: liquidity only $… | 71 | -58% | -89% | -56% | -89% | -56% | -93% |
| skip: coin is … min old | 70 | -14% | -4% | -32% | -26% | -38% | -49% |
| skip: top traders only bought $… | 32 | -24% | -10% | +39% | -10% | -12% | -10% |
| skip: no DEX Screener price yet | 22 | - | - | - | - | - | - |
| skip: market cap $… outside range | 17 | +10% | +17% | -67% | -100% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.57 (-0.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
