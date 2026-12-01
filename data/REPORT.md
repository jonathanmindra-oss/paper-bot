# Paper-trading scoreboard

Updated 2026-12-01 15:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $33.08 (-33.8%) = cash $33.08 + open coins $0.00 (started $50.00)
- Closed trades: 8 | wins 1 | open 0
- Profit: -$16.92 | average win +$5.09 | average loss -$3.14
- Profit without the single best trade: -$22.01
- How trades ended: stop loss 6, take profit 1, time limit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-01 03:55 | mihao | -$1.09 | time limit (-20%) |
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |

**Alert scorecard** (662 FOMO alerts logged, 8 bought; 320 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 562 | -21% | -34% | 23% | -15% | -21% |
| 6 hours | 517 | -42% | -75% | 17% | -87% | -42% |
| 24 hours | 336 | -58% | -83% | 10% | -62% | -58% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 194 | -16% | -29% | 22% |
| 1 hour | Not trending | 349 | -24% | -48% | 23% |
| 1 hour | Graduated | 431 | -10% | -23% | 26% |
| 1 hour | Still bonding | 115 | -61% | -100% | 10% |
| 6 hours | Trending | 177 | -37% | -64% | 16% |
| 6 hours | Not trending | 339 | -45% | -82% | 17% |
| 6 hours | Graduated | 409 | -35% | -64% | 20% |
| 6 hours | Still bonding | 108 | -68% | -100% | 6% |
| 24 hours | Trending | 97 | -51% | -76% | 12% |
| 24 hours | Not trending | 220 | -63% | -89% | 10% |
| 24 hours | Graduated | 245 | -53% | -79% | 11% |
| 24 hours | Still bonding | 75 | -79% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 143 | +21% | -20% | 29% |
| 1 hour | Not copycat | 419 | -36% | -44% | 21% |
| 6 hours | Copycat | 140 | -21% | -76% | 19% |
| 6 hours | Not copycat | 377 | -50% | -74% | 16% |
| 24 hours | Copycat | 90 | -41% | -79% | 13% |
| 24 hours | Not copycat | 246 | -64% | -87% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 320 | -16% | -15% | -33% | -38% | -40% | -63% |
| skip: top traders already selling | 191 | -40% | -50% | -62% | -76% | -81% | -88% |
| skip: only … top traders still holding | 161 | +10% | -60% | -8% | -82% | -49% | -87% |
| skip: coin is … min old | 107 | -14% | -9% | -37% | -35% | -41% | -49% |
| skip: liquidity only $… | 93 | -53% | -59% | -58% | -85% | -61% | -93% |
| skip: top traders only bought $… | 34 | -26% | -17% | -41% | -100% | -14% | -9% |
| skip: market cap $… outside range | 30 | +7% | +2% | -45% | -1% | -7% | -7% |
| skip: no DEX Screener price yet | 26 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $51.06 (+2.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
