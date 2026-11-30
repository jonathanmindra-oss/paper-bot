# Paper-trading scoreboard

Updated 2026-11-30 19:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $34.96 (-30.1%) = cash $31.31 + open coins $3.65 (started $50.00)
- Closed trades: 6 | wins 1 | open 1
- Profit: -$13.69 | average win +$5.09 | average loss -$3.76
- Profit without the single best trade: -$18.78
- How trades ended: stop loss 5, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -27% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |

**Alert scorecard** (446 FOMO alerts logged, 7 bought; 218 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 389 | -17% | -39% | 25% | -18% | -17% |
| 6 hours | 278 | -32% | -77% | 18% | -94% | -31% |
| 24 hours | 147 | -41% | -71% | 12% | -48% | -41% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 112 | -8% | -26% | 25% |
| 1 hour | Not trending | 258 | -21% | -63% | 24% |
| 1 hour | Graduated | 286 | -4% | -26% | 29% |
| 1 hour | Still bonding | 87 | -59% | -100% | 9% |
| 6 hours | Trending | 85 | -28% | -69% | 15% |
| 6 hours | Not trending | 192 | -34% | -82% | 19% |
| 6 hours | Graduated | 214 | -22% | -59% | 22% |
| 6 hours | Still bonding | 64 | -64% | -100% | 5% |
| 24 hours | Trending | 40 | -39% | -64% | 10% |
| 24 hours | Not trending | 89 | -44% | -81% | 15% |
| 24 hours | Graduated | 102 | -34% | -66% | 15% |
| 24 hours | Still bonding | 29 | -70% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 113 | +34% | -20% | 32% |
| 1 hour | Not copycat | 276 | -38% | -55% | 22% |
| 6 hours | Copycat | 80 | +17% | -66% | 24% |
| 6 hours | Not copycat | 198 | -52% | -84% | 16% |
| 24 hours | Copycat | 60 | -26% | -74% | 17% |
| 24 hours | Not copycat | 87 | -52% | -68% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 218 | -17% | -15% | -35% | -31% | -28% | -22% |
| skip: only … top traders still holding | 119 | +25% | -67% | +6% | -84% | +10% | -74% |
| skip: top traders already selling | 114 | -44% | -51% | -65% | -80% | -74% | -80% |
| skip: coin is … min old | 66 | -14% | -4% | -33% | -26% | -36% | -46% |
| skip: liquidity only $… | 66 | -57% | -92% | -55% | -89% | -53% | -93% |
| skip: top traders only bought $… | 29 | -24% | -10% | +39% | -10% | -23% | -17% |
| skip: market cap $… outside range | 17 | +12% | +17% | -1% | -1% | -7% | -7% |
| skip: no DEX Screener price yet | 16 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $48.99 (-2.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
