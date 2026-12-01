# Paper-trading scoreboard

Updated 2026-12-01 22:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $30.17 (-39.7%) = cash $26.53 + open coins $3.64 (started $50.00)
- Closed trades: 10 | wins 1 | open 1
- Profit: -$20.52 | average win +$5.09 | average loss -$2.85
- Profit without the single best trade: -$25.61
- How trades ended: stop loss 8, take profit 1, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| DELULU | 12-01 22:10 | $2.95 | +24% |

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
| 12-01 20:05 | charity | -$2.11 | stop loss (-63%) |
| 12-01 20:50 | DRAFT | -$1.49 | stop loss (-47%) |

**Alert scorecard** (840 FOMO alerts logged, 11 bought; 369 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 732 | -20% | -27% | 26% | -33% | -20% |
| 6 hours | 600 | -40% | -69% | 19% | -87% | -40% |
| 24 hours | 449 | -55% | -84% | 11% | -62% | -55% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 296 | -14% | -15% | 28% |
| 1 hour | Not trending | 417 | -25% | -42% | 24% |
| 1 hour | Graduated | 593 | -11% | -16% | 28% |
| 1 hour | Still bonding | 123 | -62% | -100% | 11% |
| 6 hours | Trending | 226 | -34% | -57% | 22% |
| 6 hours | Not trending | 373 | -44% | -78% | 17% |
| 6 hours | Graduated | 486 | -34% | -59% | 22% |
| 6 hours | Still bonding | 114 | -67% | -100% | 6% |
| 24 hours | Trending | 136 | -44% | -71% | 14% |
| 24 hours | Not trending | 294 | -62% | -90% | 10% |
| 24 hours | Graduated | 330 | -49% | -79% | 12% |
| 24 hours | Still bonding | 103 | -80% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 191 | +13% | -20% | 30% |
| 1 hour | Not copycat | 541 | -32% | -32% | 24% |
| 6 hours | Copycat | 154 | -23% | -71% | 20% |
| 6 hours | Not copycat | 446 | -46% | -68% | 19% |
| 24 hours | Copycat | 133 | -54% | -85% | 12% |
| 24 hours | Not copycat | 316 | -56% | -82% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 369 | -17% | -16% | -33% | -39% | -37% | -60% |
| skip: top traders already selling | 235 | -37% | -47% | -62% | -76% | -80% | -87% |
| skip: only … top traders still holding | 182 | +3% | -56% | -14% | -78% | -33% | -85% |
| skip: coin is … min old | 124 | -10% | -8% | -34% | -33% | -42% | -53% |
| skip: liquidity only $… | 112 | -49% | -50% | -52% | -80% | -62% | -89% |
| skip: market cap $… outside range | 91 | +2% | +0% | -26% | +2% | -50% | -100% |
| skip: top traders only bought $… | 37 | -25% | -17% | -39% | -100% | -57% | -95% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 4 | +16% | +1% | -89% | -89% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.76 (+1.5%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
