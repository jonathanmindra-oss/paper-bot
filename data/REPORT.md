# Paper-trading scoreboard

Updated 2026-12-01 03:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $33.12 (-33.8%) = cash $29.17 + open coins $3.95 (started $50.00)
- Closed trades: 7 | wins 1 | open 1
- Profit: -$15.83 | average win +$5.09 | average loss -$3.49
- Profit without the single best trade: -$20.92
- How trades ended: stop loss 6, take profit 1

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
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |

**Alert scorecard** (575 FOMO alerts logged, 8 bought; 286 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 492 | -20% | -37% | 23% | -15% | -20% |
| 6 hours | 389 | -40% | -81% | 18% | -96% | -40% |
| 24 hours | 246 | -50% | -73% | 11% | -56% | -50% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 165 | -16% | -32% | 21% |
| 1 hour | Not trending | 308 | -23% | -53% | 23% |
| 1 hour | Graduated | 373 | -10% | -27% | 26% |
| 1 hour | Still bonding | 103 | -57% | -100% | 12% |
| 6 hours | Trending | 116 | -29% | -60% | 19% |
| 6 hours | Not trending | 272 | -45% | -86% | 17% |
| 6 hours | Graduated | 297 | -31% | -69% | 22% |
| 6 hours | Still bonding | 92 | -70% | -100% | 5% |
| 24 hours | Trending | 77 | -48% | -70% | 12% |
| 24 hours | Not trending | 150 | -53% | -80% | 12% |
| 24 hours | Graduated | 182 | -46% | -71% | 12% |
| 24 hours | Still bonding | 48 | -71% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 138 | +23% | -21% | 30% |
| 1 hour | Not copycat | 354 | -37% | -51% | 21% |
| 6 hours | Copycat | 122 | -19% | -80% | 18% |
| 6 hours | Not copycat | 267 | -50% | -83% | 18% |
| 24 hours | Copycat | 86 | -39% | -79% | 13% |
| 24 hours | Not copycat | 160 | -55% | -72% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 286 | -15% | -14% | -28% | -26% | -56% | -74% |
| skip: top traders already selling | 174 | -43% | -50% | -66% | -82% | -79% | -85% |
| skip: only … top traders still holding | 139 | +20% | -60% | -2% | -83% | -30% | -81% |
| skip: coin is … min old | 86 | -14% | -7% | -31% | -26% | -37% | -45% |
| skip: liquidity only $… | 81 | -52% | -58% | -60% | -88% | -55% | -89% |
| skip: top traders only bought $… | 33 | -26% | -17% | -40% | -100% | -8% | -9% |
| skip: no DEX Screener price yet | 25 | - | - | - | - | - | - |
| skip: market cap $… outside range | 17 | +10% | +17% | -56% | -100% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.98 (+2.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
