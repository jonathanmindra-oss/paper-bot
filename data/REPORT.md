# Paper-trading scoreboard

Updated 2026-12-01 18:36 UTC. Fake money only.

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

**Alert scorecard** (748 FOMO alerts logged, 8 bought; 335 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 644 | -19% | -31% | 26% | -15% | -19% |
| 6 hours | 526 | -43% | -75% | 17% | -87% | -42% |
| 24 hours | 402 | -55% | -85% | 11% | -62% | -55% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 240 | -12% | -20% | 28% |
| 1 hour | Not trending | 385 | -24% | -44% | 24% |
| 1 hour | Graduated | 510 | -10% | -20% | 29% |
| 1 hour | Still bonding | 118 | -61% | -100% | 11% |
| 6 hours | Trending | 181 | -38% | -65% | 16% |
| 6 hours | Not trending | 344 | -45% | -82% | 17% |
| 6 hours | Graduated | 414 | -36% | -64% | 20% |
| 6 hours | Still bonding | 112 | -69% | -100% | 5% |
| 24 hours | Trending | 111 | -41% | -71% | 15% |
| 24 hours | Not trending | 272 | -62% | -93% | 10% |
| 24 hours | Graduated | 295 | -49% | -80% | 12% |
| 24 hours | Still bonding | 91 | -78% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 161 | +21% | -19% | 32% |
| 1 hour | Not copycat | 483 | -33% | -36% | 24% |
| 6 hours | Copycat | 142 | -22% | -76% | 19% |
| 6 hours | Not copycat | 384 | -50% | -74% | 16% |
| 24 hours | Copycat | 120 | -55% | -86% | 11% |
| 24 hours | Not copycat | 282 | -55% | -83% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 335 | -16% | -15% | -33% | -38% | -34% | -54% |
| skip: top traders already selling | 214 | -38% | -50% | -63% | -77% | -80% | -87% |
| skip: only … top traders still holding | 174 | +4% | -56% | -9% | -82% | -31% | -87% |
| skip: coin is … min old | 118 | -9% | -8% | -37% | -36% | -40% | -46% |
| skip: liquidity only $… | 105 | -47% | -49% | -58% | -85% | -64% | -93% |
| skip: market cap $… outside range | 50 | +6% | +2% | -45% | -1% | -66% | -100% |
| skip: top traders only bought $… | 36 | -24% | -10% | -41% | -100% | -57% | -95% |
| skip: no DEX Screener price yet | 31 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $51.07 (+2.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
