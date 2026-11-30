# Paper-trading scoreboard

Updated 2026-11-30 03:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $43.47 (-13.1%) = cash $33.29 + open coins $10.18 (started $50.00)
- Closed trades: 4 | wins 1 | open 2
- Profit: -$7.46 | average win +$5.09 | average loss -$4.18
- Profit without the single best trade: -$12.55
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -18% |
| Peepleware | 11-30 03:00 | $4.25 | +45% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |

**Alert scorecard** (253 FOMO alerts logged, 6 bought; 118 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 210 | +14% | -19% | 30% | -16% | +14% |
| 6 hours | 125 | +4% | -51% | 22% | -100% | +4% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 69 | +13% | -15% | 28% |
| 1 hour | Not trending | 122 | +19% | -27% | 30% |
| 1 hour | Graduated | 157 | +28% | -11% | 33% |
| 1 hour | Still bonding | 37 | -33% | -100% | 14% |
| 6 hours | Trending | 36 | +12% | -38% | 14% |
| 6 hours | Not trending | 88 | +0% | -66% | 25% |
| 6 hours | Graduated | 101 | +13% | -40% | 25% |
| 6 hours | Still bonding | 24 | -35% | -100% | 8% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 79 | +62% | -21% | 24% |
| 1 hour | Not copycat | 131 | -15% | -15% | 34% |
| 6 hours | Copycat | 61 | +41% | -40% | 28% |
| 6 hours | Not copycat | 64 | -32% | -53% | 16% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 118 | -21% | -16% | -34% | -27% | - | - |
| skip: top traders already selling | 73 | -37% | -35% | -54% | -78% | - | - |
| skip: only … top traders still holding | 62 | +139% | -27% | +192% | -63% | - | - |
| skip: coin is … min old | 49 | -4% | -2% | -26% | -31% | - | - |
| skip: liquidity only $… | 43 | -49% | -50% | -59% | -97% | - | - |
| skip: top traders only bought $… | 11 | +9% | -1% | -18% | -13% | - | - |
| skip: already holding it | 3 | +0% | +0% | - | - | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.37 (+0.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
