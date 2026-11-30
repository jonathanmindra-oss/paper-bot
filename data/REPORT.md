# Paper-trading scoreboard

Updated 2026-11-30 19:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.07 (-29.9%) = cash $31.31 + open coins $3.76 (started $50.00)
- Closed trades: 6 | wins 1 | open 1
- Profit: -$13.69 | average win +$5.09 | average loss -$3.76
- Profit without the single best trade: -$18.78
- How trades ended: stop loss 5, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -24% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |

**Alert scorecard** (435 FOMO alerts logged, 7 bought; 216 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 381 | -16% | -38% | 25% | -18% | -16% |
| 6 hours | 273 | -31% | -77% | 18% | -94% | -31% |
| 24 hours | 128 | -39% | -69% | 12% | -48% | -39% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 109 | -7% | -26% | 25% |
| 1 hour | Not trending | 253 | -20% | -66% | 25% |
| 1 hour | Graduated | 280 | -3% | -25% | 29% |
| 1 hour | Still bonding | 85 | -58% | -100% | 9% |
| 6 hours | Trending | 85 | -28% | -69% | 15% |
| 6 hours | Not trending | 187 | -33% | -82% | 20% |
| 6 hours | Graduated | 209 | -21% | -59% | 22% |
| 6 hours | Still bonding | 64 | -64% | -100% | 5% |
| 24 hours | Trending | 35 | -37% | -64% | 11% |
| 24 hours | Not trending | 75 | -41% | -82% | 15% |
| 24 hours | Graduated | 88 | -33% | -66% | 15% |
| 24 hours | Still bonding | 24 | -63% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 113 | +34% | -20% | 32% |
| 1 hour | Not copycat | 268 | -37% | -57% | 22% |
| 6 hours | Copycat | 80 | +17% | -66% | 24% |
| 6 hours | Not copycat | 193 | -51% | -84% | 16% |
| 24 hours | Copycat | 49 | -18% | -71% | 18% |
| 24 hours | Not copycat | 79 | -52% | -67% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 216 | -17% | -14% | -35% | -31% | -22% | -18% |
| skip: only … top traders still holding | 117 | +25% | -67% | +6% | -84% | +18% | -72% |
| skip: top traders already selling | 113 | -43% | -51% | -64% | -80% | -77% | -84% |
| skip: coin is … min old | 65 | -14% | -4% | -31% | -26% | -32% | -45% |
| skip: liquidity only $… | 64 | -57% | -92% | -57% | -93% | -50% | -91% |
| skip: top traders only bought $… | 29 | -24% | -10% | +39% | -10% | -25% | -17% |
| skip: market cap $… outside range | 15 | +12% | +17% | -1% | -1% | -6% | -6% |
| skip: no DEX Screener price yet | 13 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.04 (-1.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
