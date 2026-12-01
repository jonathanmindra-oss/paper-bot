# Paper-trading scoreboard

Updated 2026-12-01 00:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $32.91 (-34.2%) = cash $29.17 + open coins $3.74 (started $50.00)
- Closed trades: 7 | wins 1 | open 1
- Profit: -$15.83 | average win +$5.09 | average loss -$3.49
- Profit without the single best trade: -$20.92
- How trades ended: stop loss 6, take profit 1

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
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |

**Alert scorecard** (542 FOMO alerts logged, 8 bought; 271 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 458 | -19% | -37% | 24% | -15% | -19% |
| 6 hours | 363 | -38% | -82% | 18% | -96% | -38% |
| 24 hours | 211 | -48% | -72% | 10% | -48% | -48% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 151 | -16% | -32% | 21% |
| 1 hour | Not trending | 288 | -21% | -53% | 24% |
| 1 hour | Graduated | 340 | -8% | -26% | 27% |
| 1 hour | Still bonding | 102 | -57% | -100% | 12% |
| 6 hours | Trending | 104 | -24% | -53% | 21% |
| 6 hours | Not trending | 258 | -44% | -87% | 17% |
| 6 hours | Graduated | 280 | -29% | -69% | 22% |
| 6 hours | Still bonding | 83 | -69% | -100% | 6% |
| 24 hours | Trending | 67 | -50% | -70% | 9% |
| 24 hours | Not trending | 125 | -49% | -79% | 12% |
| 24 hours | Graduated | 154 | -41% | -67% | 12% |
| 24 hours | Still bonding | 41 | -78% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 129 | +28% | -20% | 32% |
| 1 hour | Not copycat | 329 | -37% | -52% | 21% |
| 6 hours | Copycat | 113 | -16% | -80% | 18% |
| 6 hours | Not copycat | 250 | -48% | -83% | 19% |
| 24 hours | Copycat | 85 | -40% | -79% | 12% |
| 24 hours | Not copycat | 126 | -53% | -67% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 271 | -16% | -14% | -27% | -22% | -46% | -54% |
| skip: top traders already selling | 165 | -44% | -51% | -64% | -80% | -78% | -85% |
| skip: only … top traders still holding | 131 | +22% | -61% | +1% | -84% | -21% | -80% |
| skip: liquidity only $… | 79 | -52% | -59% | -58% | -93% | -55% | -90% |
| skip: coin is … min old | 73 | -14% | -5% | -31% | -25% | -33% | -44% |
| skip: top traders only bought $… | 32 | -24% | -10% | -40% | -100% | -12% | -10% |
| skip: no DEX Screener price yet | 25 | - | - | - | - | - | - |
| skip: market cap $… outside range | 17 | +10% | +17% | -66% | -100% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.10 (+0.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
