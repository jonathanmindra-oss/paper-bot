# Paper-trading scoreboard

Updated 2026-12-01 20:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $32.74 (-34.5%) = cash $29.77 + open coins $2.97 (started $50.00)
- Closed trades: 8 | wins 1 | open 1
- Profit: -$16.92 | average win +$5.09 | average loss -$3.14
- Profit without the single best trade: -$22.01
- How trades ended: stop loss 6, take profit 1, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| charity | 12-01 19:55 | $3.31 | -10% |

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

**Alert scorecard** (778 FOMO alerts logged, 9 bought; 343 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 682 | -20% | -31% | 26% | -15% | -20% |
| 6 hours | 535 | -43% | -74% | 16% | -87% | -42% |
| 24 hours | 415 | -55% | -85% | 11% | -62% | -55% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 269 | -14% | -20% | 28% |
| 1 hour | Not trending | 394 | -25% | -45% | 24% |
| 1 hour | Graduated | 545 | -11% | -20% | 29% |
| 1 hour | Still bonding | 121 | -61% | -100% | 11% |
| 6 hours | Trending | 185 | -38% | -64% | 16% |
| 6 hours | Not trending | 349 | -45% | -80% | 17% |
| 6 hours | Graduated | 423 | -36% | -64% | 19% |
| 6 hours | Still bonding | 112 | -69% | -100% | 5% |
| 24 hours | Trending | 115 | -42% | -71% | 15% |
| 24 hours | Not trending | 281 | -62% | -93% | 10% |
| 24 hours | Graduated | 304 | -48% | -80% | 12% |
| 24 hours | Still bonding | 95 | -79% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 178 | +14% | -21% | 29% |
| 1 hour | Not copycat | 504 | -32% | -35% | 24% |
| 6 hours | Copycat | 143 | -22% | -76% | 19% |
| 6 hours | Not copycat | 392 | -50% | -73% | 16% |
| 24 hours | Copycat | 123 | -53% | -86% | 12% |
| 24 hours | Not copycat | 292 | -56% | -84% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 343 | -17% | -15% | -33% | -38% | -35% | -54% |
| skip: top traders already selling | 219 | -39% | -50% | -63% | -77% | -81% | -87% |
| skip: only … top traders still holding | 174 | +4% | -56% | -10% | -82% | -32% | -87% |
| skip: coin is … min old | 122 | -9% | -8% | -37% | -36% | -39% | -45% |
| skip: liquidity only $… | 106 | -49% | -50% | -58% | -85% | -64% | -92% |
| skip: market cap $… outside range | 68 | +5% | +2% | -42% | -24% | -50% | -100% |
| skip: top traders only bought $… | 36 | -24% | -10% | -41% | -100% | -57% | -95% |
| skip: no DEX Screener price yet | 32 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $51.09 (+2.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
