# Paper-trading scoreboard

Updated 2026-12-01 23:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $27.14 (-45.7%) = cash $25.31 + open coins $1.83 (started $50.00)
- Closed trades: 11 | wins 1 | open 1
- Profit: -$21.88 | average win +$5.09 | average loss -$2.70
- Profit without the single best trade: -$26.97
- How trades ended: stop loss 9, take profit 1, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Warren | 12-01 23:25 | $2.81 | -34% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |
| 12-01 20:05 | charity | -$2.11 | stop loss (-63%) |
| 12-01 20:50 | DRAFT | -$1.49 | stop loss (-47%) |
| 12-01 23:05 | DELULU | -$1.36 | stop loss (-45%) |

**Alert scorecard** (864 FOMO alerts logged, 12 bought; 383 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 759 | -20% | -26% | 26% | -34% | -20% |
| 6 hours | 616 | -40% | -69% | 19% | -87% | -40% |
| 24 hours | 472 | -55% | -84% | 11% | -53% | -55% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 305 | -14% | -15% | 28% |
| 1 hour | Not trending | 435 | -24% | -36% | 23% |
| 1 hour | Graduated | 619 | -11% | -15% | 28% |
| 1 hour | Still bonding | 124 | -62% | -100% | 10% |
| 6 hours | Trending | 231 | -33% | -57% | 22% |
| 6 hours | Not trending | 384 | -44% | -77% | 17% |
| 6 hours | Graduated | 502 | -34% | -59% | 22% |
| 6 hours | Still bonding | 114 | -67% | -100% | 6% |
| 24 hours | Trending | 151 | -44% | -71% | 16% |
| 24 hours | Not trending | 302 | -62% | -89% | 10% |
| 24 hours | Graduated | 349 | -48% | -77% | 13% |
| 24 hours | Still bonding | 107 | -80% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 197 | +11% | -20% | 30% |
| 1 hour | Not copycat | 562 | -31% | -31% | 24% |
| 6 hours | Copycat | 159 | -23% | -70% | 21% |
| 6 hours | Not copycat | 457 | -46% | -68% | 18% |
| 24 hours | Copycat | 135 | -54% | -85% | 12% |
| 24 hours | Not copycat | 337 | -55% | -82% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 383 | -18% | -17% | -34% | -39% | -38% | -60% |
| skip: top traders already selling | 243 | -34% | -46% | -62% | -76% | -76% | -87% |
| skip: only … top traders still holding | 188 | +2% | -55% | -14% | -78% | -33% | -84% |
| skip: coin is … min old | 125 | -10% | -8% | -33% | -31% | -42% | -53% |
| skip: liquidity only $… | 114 | -50% | -50% | -51% | -79% | -63% | -88% |
| skip: market cap $… outside range | 96 | -1% | -0% | -26% | -1% | -50% | -100% |
| skip: top traders only bought $… | 37 | -25% | -17% | -38% | -97% | -57% | -95% |
| skip: no DEX Screener price yet | 36 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 4 | -2% | +0% | -89% | -89% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.38 (+0.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
