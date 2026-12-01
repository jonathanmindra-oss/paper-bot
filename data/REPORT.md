# Paper-trading scoreboard

Updated 2026-12-01 01:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $33.00 (-34.0%) = cash $29.17 + open coins $3.83 (started $50.00)
- Closed trades: 7 | wins 1 | open 1
- Profit: -$15.83 | average win +$5.09 | average loss -$3.49
- Profit without the single best trade: -$20.92
- How trades ended: stop loss 6, take profit 1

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
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |

**Alert scorecard** (552 FOMO alerts logged, 8 bought; 277 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 470 | -19% | -37% | 24% | -15% | -19% |
| 6 hours | 371 | -39% | -82% | 19% | -96% | -38% |
| 24 hours | 223 | -48% | -72% | 11% | -48% | -48% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 156 | -16% | -31% | 22% |
| 1 hour | Not trending | 295 | -21% | -53% | 24% |
| 1 hour | Graduated | 352 | -8% | -26% | 27% |
| 1 hour | Still bonding | 102 | -57% | -100% | 12% |
| 6 hours | Trending | 107 | -25% | -54% | 21% |
| 6 hours | Not trending | 263 | -44% | -87% | 18% |
| 6 hours | Graduated | 285 | -29% | -69% | 22% |
| 6 hours | Still bonding | 86 | -70% | -100% | 6% |
| 24 hours | Trending | 70 | -50% | -69% | 9% |
| 24 hours | Not trending | 134 | -50% | -80% | 13% |
| 24 hours | Graduated | 166 | -42% | -67% | 13% |
| 24 hours | Still bonding | 41 | -78% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 130 | +28% | -20% | 32% |
| 1 hour | Not copycat | 340 | -37% | -51% | 21% |
| 6 hours | Copycat | 116 | -16% | -79% | 19% |
| 6 hours | Not copycat | 255 | -49% | -84% | 18% |
| 24 hours | Copycat | 86 | -39% | -79% | 13% |
| 24 hours | Not copycat | 137 | -54% | -70% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 277 | -16% | -15% | -28% | -24% | -47% | -61% |
| skip: top traders already selling | 168 | -43% | -51% | -65% | -80% | -78% | -85% |
| skip: only … top traders still holding | 133 | +21% | -60% | +1% | -84% | -29% | -82% |
| skip: liquidity only $… | 81 | -52% | -58% | -59% | -92% | -53% | -90% |
| skip: coin is … min old | 75 | -14% | -5% | -31% | -25% | -35% | -44% |
| skip: top traders only bought $… | 33 | -24% | -10% | -40% | -100% | -10% | -10% |
| skip: no DEX Screener price yet | 25 | - | - | - | - | - | - |
| skip: market cap $… outside range | 17 | +10% | +17% | -56% | -100% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.08 (+0.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
