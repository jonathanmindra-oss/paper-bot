# Paper-trading scoreboard

Updated 2026-11-29 23:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.48 (-17.0%) = cash $37.54 + open coins $3.94 (started $50.00)
- Closed trades: 4 | wins 1 | open 1
- Profit: -$7.46 | average win +$5.09 | average loss -$4.18
- Profit without the single best trade: -$12.55
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -21% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |

**Alert scorecard** (210 FOMO alerts logged, 5 bought; 69 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 177 | +18% | -20% | 28% | -16% | +19% |
| 6 hours | 46 | -66% | -81% | 7% | -100% | -66% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 62 | +18% | -14% | 27% |
| 1 hour | Not trending | 96 | +24% | -32% | 26% |
| 1 hour | Graduated | 130 | +32% | -14% | 29% |
| 1 hour | Still bonding | 31 | -20% | -100% | 16% |
| 6 hours | Trending | 9 | -52% | -50% | 0% |
| 6 hours | Not trending | 37 | -70% | -85% | 8% |
| 6 hours | Graduated | 39 | -60% | -77% | 8% |
| 6 hours | Still bonding | 7 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 74 | +69% | -20% | 24% |
| 1 hour | Not copycat | 103 | -19% | -19% | 30% |
| 6 hours | Copycat | 19 | -74% | -85% | 5% |
| 6 hours | Not copycat | 27 | -61% | -77% | 7% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 69 | -23% | -16% | -15% | -6% | - | - |
| skip: top traders already selling | 68 | -35% | -34% | -71% | -83% | - | - |
| skip: only … top traders still holding | 44 | +178% | -34% | -69% | -81% | - | - |
| skip: coin is … min old | 40 | -7% | -4% | -31% | -45% | - | - |
| skip: liquidity only $… | 37 | -46% | -49% | -91% | -100% | - | - |
| skip: top traders only bought $… | 9 | +10% | -1% | -13% | -13% | - | - |
| skip: already holding it | 2 | +0% | +0% | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | - | - | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.00 (+0.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
