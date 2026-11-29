# Paper-trading scoreboard

Updated 2026-11-29 22:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.90 (-16.2%) = cash $37.54 + open coins $4.36 (started $50.00)
- Closed trades: 4 | wins 1 | open 1
- Profit: -$7.46 | average win +$5.09 | average loss -$4.18
- Profit without the single best trade: -$12.55
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -12% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |

**Alert scorecard** (187 FOMO alerts logged, 5 bought; 52 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 143 | +31% | -17% | 31% | -16% | +33% |
| 6 hours | 19 | -61% | -80% | 11% | -100% | -59% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 42 | +43% | -7% | 38% |
| 1 hour | Not trending | 82 | +36% | -32% | 27% |
| 1 hour | Graduated | 101 | +48% | -10% | 34% |
| 1 hour | Still bonding | 26 | -4% | -100% | 19% |
| 6 hours | Trending | 2 | -57% | -57% | 0% |
| 6 hours | Not trending | 17 | -62% | -80% | 12% |
| 6 hours | Graduated | 15 | -51% | -73% | 13% |
| 6 hours | Still bonding | 4 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 60 | +93% | -14% | 30% |
| 1 hour | Not copycat | 83 | -13% | -19% | 33% |
| 6 hours | Copycat | 10 | -67% | -76% | 0% |
| 6 hours | Not copycat | 9 | -54% | -100% | 22% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: top traders already selling | 56 | -33% | -30% | -69% | -76% | - | - |
| skip: under … FOMO traders | 52 | -21% | -14% | -2% | -4% | - | - |
| skip: only … top traders still holding | 39 | +244% | -27% | -45% | -45% | - | - |
| skip: coin is … min old | 37 | -7% | -5% | +112% | +112% | - | - |
| skip: liquidity only $… | 34 | -49% | -72% | -95% | -100% | - | - |
| skip: top traders only bought $… | 9 | +6% | -1% | -13% | -13% | - | - |
| skip: already holding it | 2 | +0% | +0% | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | - | - | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.39 (-1.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
