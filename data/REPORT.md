# Paper-trading scoreboard

Updated 2026-11-30 01:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.81 (-16.4%) = cash $37.54 + open coins $4.27 (started $50.00)
- Closed trades: 4 | wins 1 | open 1
- Profit: -$7.46 | average win +$5.09 | average loss -$4.18
- Profit without the single best trade: -$12.55
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |

**Alert scorecard** (225 FOMO alerts logged, 5 bought; 85 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 193 | +12% | -22% | 27% | -16% | +12% |
| 6 hours | 91 | +15% | -73% | 19% | -100% | +16% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 66 | +13% | -19% | 26% |
| 1 hour | Not trending | 108 | +16% | -35% | 26% |
| 1 hour | Graduated | 141 | +26% | -15% | 29% |
| 1 hour | Still bonding | 36 | -31% | -100% | 14% |
| 6 hours | Trending | 27 | +32% | -43% | 19% |
| 6 hours | Not trending | 64 | +8% | -80% | 19% |
| 6 hours | Graduated | 73 | +22% | -52% | 21% |
| 6 hours | Still bonding | 18 | -13% | -100% | 11% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 78 | +63% | -21% | 23% |
| 1 hour | Not copycat | 115 | -23% | -27% | 30% |
| 6 hours | Copycat | 44 | +65% | -73% | 25% |
| 6 hours | Not copycat | 47 | -32% | -63% | 13% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 85 | -22% | -11% | -19% | -7% | - | - |
| skip: top traders already selling | 68 | -37% | -35% | -71% | -80% | - | - |
| skip: only … top traders still holding | 52 | +145% | -47% | +251% | -50% | - | - |
| skip: coin is … min old | 45 | -6% | -2% | -24% | -26% | - | - |
| skip: liquidity only $… | 37 | -49% | -50% | -60% | -97% | - | - |
| skip: top traders only bought $… | 10 | +10% | -1% | -16% | -16% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: already holding it | 2 | +0% | +0% | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.36 (+0.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
