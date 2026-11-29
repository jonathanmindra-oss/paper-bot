# Paper-trading scoreboard

Updated 2026-11-29 23:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.85 (-16.3%) = cash $37.54 + open coins $4.31 (started $50.00)
- Closed trades: 4 | wins 1 | open 1
- Profit: -$7.46 | average win +$5.09 | average loss -$4.18
- Profit without the single best trade: -$12.55
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -13% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |

**Alert scorecard** (205 FOMO alerts logged, 5 bought; 59 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 164 | +22% | -19% | 29% | -16% | +23% |
| 6 hours | 28 | -67% | -81% | 7% | -100% | -66% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 52 | +28% | -11% | 31% |
| 1 hour | Not trending | 93 | +26% | -34% | 27% |
| 1 hour | Graduated | 118 | +38% | -12% | 31% |
| 1 hour | Still bonding | 30 | -17% | -100% | 17% |
| 6 hours | Trending | 5 | -59% | -51% | 0% |
| 6 hours | Not trending | 23 | -69% | -82% | 9% |
| 6 hours | Graduated | 23 | -60% | -79% | 9% |
| 6 hours | Still bonding | 5 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 66 | +81% | -15% | 27% |
| 1 hour | Not copycat | 98 | -18% | -23% | 31% |
| 6 hours | Copycat | 12 | -73% | -79% | 0% |
| 6 hours | Not copycat | 16 | -63% | -84% | 12% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: top traders already selling | 67 | -35% | -35% | -70% | -76% | - | - |
| skip: under … FOMO traders | 59 | -25% | -17% | -14% | -5% | - | - |
| skip: only … top traders still holding | 43 | +191% | -34% | -69% | -81% | - | - |
| skip: coin is … min old | 38 | -7% | -5% | +112% | +112% | - | - |
| skip: liquidity only $… | 36 | -47% | -49% | -96% | -100% | - | - |
| skip: top traders only bought $… | 9 | +10% | -1% | -13% | -13% | - | - |
| skip: already holding it | 2 | +0% | +0% | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | - | - | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.17 (-1.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
