# Paper-trading scoreboard

Updated 2026-11-30 07:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.28 (-21.4%) = cash $35.33 + open coins $3.95 (started $50.00)
- Closed trades: 5 | wins 1 | open 1
- Profit: -$9.67 | average win +$5.09 | average loss -$3.69
- Profit without the single best trade: -$14.76
- How trades ended: stop loss 4, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -21% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |

**Alert scorecard** (307 FOMO alerts logged, 6 bought; 142 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 280 | -4% | -32% | 25% | -1% | -4% |
| 6 hours | 183 | -14% | -62% | 21% | -100% | -14% |
| 24 hours | 46 | -52% | -52% | 4% | -36% | -54% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 91 | -0% | -25% | 25% |
| 1 hour | Not trending | 170 | -4% | -51% | 23% |
| 1 hour | Graduated | 206 | +10% | -22% | 28% |
| 1 hour | Still bonding | 58 | -48% | -100% | 10% |
| 6 hours | Trending | 62 | -16% | -51% | 15% |
| 6 hours | Not trending | 120 | -14% | -71% | 25% |
| 6 hours | Graduated | 149 | -6% | -45% | 25% |
| 6 hours | Still bonding | 34 | -52% | -100% | 6% |
| 24 hours | Trending | 10 | -55% | -46% | 10% |
| 24 hours | Not trending | 18 | -70% | -81% | 0% |
| 24 hours | Graduated | 23 | -54% | -46% | 4% |
| 24 hours | Still bonding | 7 | -85% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 79 | +62% | -21% | 24% |
| 1 hour | Not copycat | 201 | -30% | -48% | 25% |
| 6 hours | Copycat | 79 | +17% | -69% | 23% |
| 6 hours | Not copycat | 104 | -38% | -59% | 20% |
| 24 hours | Copycat | 13 | -61% | -46% | 0% |
| 24 hours | Not copycat | 33 | -49% | -58% | 6% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 142 | -22% | -19% | -35% | -36% | -17% | -17% |
| skip: only … top traders still holding | 90 | +54% | -60% | +78% | -82% | -76% | -73% |
| skip: top traders already selling | 89 | -43% | -48% | -62% | -78% | -70% | -73% |
| skip: liquidity only $… | 51 | -55% | -78% | -51% | -84% | -56% | -58% |
| skip: coin is … min old | 49 | -5% | -3% | -20% | -23% | -21% | -12% |
| skip: top traders only bought $… | 13 | +43% | +0% | -5% | -12% | -14% | -15% |
| skip: already holding it | 3 | +16% | +1% | - | - | -13% | -13% |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.09 (+0.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
