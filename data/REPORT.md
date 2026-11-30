# Paper-trading scoreboard

Updated 2026-11-30 00:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.60 (-16.8%) = cash $37.54 + open coins $4.06 (started $50.00)
- Closed trades: 4 | wins 1 | open 1
- Profit: -$7.46 | average win +$5.09 | average loss -$4.18
- Profit without the single best trade: -$12.55
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -18% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |

**Alert scorecard** (213 FOMO alerts logged, 5 bought; 71 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 185 | +14% | -21% | 27% | -16% | +15% |
| 6 hours | 64 | -7% | -78% | 16% | -100% | -5% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 66 | +13% | -19% | 26% |
| 1 hour | Not trending | 100 | +20% | -34% | 26% |
| 1 hour | Graduated | 135 | +29% | -15% | 29% |
| 1 hour | Still bonding | 34 | -27% | -100% | 15% |
| 6 hours | Trending | 17 | +25% | -50% | 12% |
| 6 hours | Not trending | 47 | -18% | -81% | 17% |
| 6 hours | Graduated | 51 | -13% | -73% | 16% |
| 6 hours | Still bonding | 13 | +15% | -100% | 15% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 76 | +66% | -21% | 24% |
| 1 hour | Not copycat | 109 | -22% | -27% | 29% |
| 6 hours | Copycat | 25 | +23% | -80% | 20% |
| 6 hours | Not copycat | 39 | -26% | -62% | 13% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 71 | -26% | -16% | -11% | -4% | - | - |
| skip: top traders already selling | 68 | -37% | -35% | -73% | -80% | - | - |
| skip: only … top traders still holding | 46 | +160% | -38% | +226% | -79% | - | - |
| skip: coin is … min old | 41 | -7% | -4% | -27% | -36% | - | - |
| skip: liquidity only $… | 37 | -48% | -50% | -67% | -95% | - | - |
| skip: top traders only bought $… | 9 | +10% | -1% | -13% | -13% | - | - |
| skip: already holding it | 2 | +0% | +0% | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | - | - | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.09 (+0.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
