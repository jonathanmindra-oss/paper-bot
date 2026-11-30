# Paper-trading scoreboard

Updated 2026-11-30 23:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.09 (-29.8%) = cash $27.68 + open coins $7.41 (started $50.00)
- Closed trades: 6 | wins 1 | open 2
- Profit: -$13.69 | average win +$5.09 | average loss -$3.76
- Profit without the single best trade: -$18.78
- How trades ended: stop loss 5, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -21% |
| 🟢 | 11-30 22:40 | $3.63 | -4% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |

**Alert scorecard** (514 FOMO alerts logged, 8 bought; 252 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 427 | -18% | -37% | 24% | -18% | -18% |
| 6 hours | 336 | -36% | -81% | 18% | -96% | -36% |
| 24 hours | 201 | -48% | -72% | 11% | -48% | -48% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 131 | -12% | -30% | 23% |
| 1 hour | Not trending | 277 | -21% | -59% | 24% |
| 1 hour | Graduated | 315 | -6% | -26% | 27% |
| 1 hour | Still bonding | 96 | -55% | -100% | 12% |
| 6 hours | Trending | 100 | -23% | -53% | 20% |
| 6 hours | Not trending | 235 | -42% | -86% | 17% |
| 6 hours | Graduated | 261 | -27% | -69% | 21% |
| 6 hours | Still bonding | 75 | -67% | -100% | 7% |
| 24 hours | Trending | 67 | -50% | -70% | 9% |
| 24 hours | Not trending | 115 | -49% | -80% | 13% |
| 24 hours | Graduated | 146 | -41% | -67% | 13% |
| 24 hours | Still bonding | 39 | -76% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 125 | +29% | -20% | 32% |
| 1 hour | Not copycat | 302 | -37% | -52% | 21% |
| 6 hours | Copycat | 105 | -10% | -78% | 18% |
| 6 hours | Not copycat | 231 | -48% | -84% | 18% |
| 24 hours | Copycat | 83 | -39% | -79% | 12% |
| 24 hours | Not copycat | 118 | -54% | -69% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 252 | -16% | -14% | -27% | -21% | -44% | -69% |
| skip: top traders already selling | 146 | -44% | -51% | -63% | -80% | -78% | -85% |
| skip: only … top traders still holding | 126 | +24% | -64% | +3% | -83% | -16% | -81% |
| skip: liquidity only $… | 76 | -54% | -66% | -57% | -93% | -54% | -90% |
| skip: coin is … min old | 73 | -14% | -5% | -32% | -26% | -36% | -46% |
| skip: top traders only bought $… | 32 | -24% | -10% | -18% | -40% | -12% | -10% |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: market cap $… outside range | 17 | +10% | +17% | -77% | -100% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.12 (+0.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
