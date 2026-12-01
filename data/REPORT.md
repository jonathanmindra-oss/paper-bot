# Paper-trading scoreboard

Updated 2026-12-01 03:05 UTC. Fake money only.

**Problem: the memes bot failed on its last run (2026-12-01 03:05 UTC): HTTPError: HTTP Error 429: Too Many Requests. Last good run: 2026-12-01 03:00.**

## Meme coins (copying FOMO top traders)

- Account value: $33.03 (-33.9%) = cash $29.17 + open coins $3.86 (started $50.00)
- Closed trades: 7 | wins 1 | open 1
- Profit: -$15.83 | average win +$5.09 | average loss -$3.49
- Profit without the single best trade: -$20.92
- How trades ended: stop loss 6, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -22% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |

**Alert scorecard** (572 FOMO alerts logged, 8 bought; 282 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 488 | -20% | -36% | 23% | -15% | -20% |
| 6 hours | 385 | -40% | -82% | 18% | -96% | -40% |
| 24 hours | 236 | -50% | -73% | 11% | -56% | -50% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 165 | -16% | -32% | 21% |
| 1 hour | Not trending | 304 | -22% | -53% | 24% |
| 1 hour | Graduated | 369 | -9% | -27% | 26% |
| 1 hour | Still bonding | 103 | -57% | -100% | 12% |
| 6 hours | Trending | 113 | -28% | -57% | 19% |
| 6 hours | Not trending | 271 | -45% | -86% | 17% |
| 6 hours | Graduated | 294 | -31% | -69% | 22% |
| 6 hours | Still bonding | 91 | -70% | -100% | 5% |
| 24 hours | Trending | 72 | -50% | -69% | 10% |
| 24 hours | Not trending | 145 | -52% | -79% | 12% |
| 24 hours | Graduated | 175 | -44% | -70% | 12% |
| 24 hours | Still bonding | 45 | -76% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 136 | +24% | -20% | 30% |
| 1 hour | Not copycat | 352 | -37% | -51% | 21% |
| 6 hours | Copycat | 122 | -19% | -80% | 18% |
| 6 hours | Not copycat | 263 | -50% | -83% | 18% |
| 24 hours | Copycat | 86 | -39% | -79% | 13% |
| 24 hours | Not copycat | 150 | -56% | -71% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 282 | -15% | -14% | -28% | -26% | -54% | -72% |
| skip: top traders already selling | 174 | -42% | -50% | -66% | -82% | -78% | -85% |
| skip: only … top traders still holding | 137 | +20% | -60% | -2% | -83% | -31% | -81% |
| skip: coin is … min old | 85 | -14% | -7% | -31% | -26% | -35% | -44% |
| skip: liquidity only $… | 81 | -52% | -58% | -60% | -90% | -55% | -89% |
| skip: top traders only bought $… | 33 | -26% | -17% | -40% | -100% | -10% | -10% |
| skip: no DEX Screener price yet | 25 | - | - | - | - | - | - |
| skip: market cap $… outside range | 17 | +10% | +17% | -56% | -100% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $51.09 (+2.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
