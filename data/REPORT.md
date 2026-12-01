# Paper-trading scoreboard

Updated 2026-12-01 08:20 UTC. Fake money only.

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

**Alert scorecard** (609 FOMO alerts logged, 8 bought; 310 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 531 | -20% | -36% | 23% | -15% | -20% |
| 6 hours | 468 | -43% | -77% | 16% | -87% | -42% |
| 24 hours | 303 | -57% | -81% | 10% | -56% | -57% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 181 | -15% | -30% | 22% |
| 1 hour | Not trending | 331 | -24% | -51% | 23% |
| 1 hour | Graduated | 406 | -10% | -26% | 26% |
| 1 hour | Still bonding | 109 | -60% | -100% | 11% |
| 6 hours | Trending | 158 | -38% | -67% | 15% |
| 6 hours | Not trending | 309 | -45% | -83% | 17% |
| 6 hours | Graduated | 368 | -35% | -66% | 19% |
| 6 hours | Still bonding | 100 | -72% | -100% | 5% |
| 24 hours | Trending | 93 | -54% | -78% | 11% |
| 24 hours | Not trending | 191 | -61% | -86% | 10% |
| 24 hours | Graduated | 220 | -52% | -77% | 10% |
| 24 hours | Still bonding | 67 | -77% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 139 | +23% | -21% | 29% |
| 1 hour | Not copycat | 392 | -36% | -47% | 21% |
| 6 hours | Copycat | 138 | -22% | -76% | 18% |
| 6 hours | Not copycat | 330 | -52% | -77% | 15% |
| 24 hours | Copycat | 86 | -39% | -79% | 13% |
| 24 hours | Not copycat | 217 | -64% | -83% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 310 | -16% | -15% | -29% | -27% | -55% | -71% |
| skip: top traders already selling | 184 | -39% | -49% | -66% | -78% | -81% | -87% |
| skip: only … top traders still holding | 148 | +14% | -60% | -6% | -82% | -48% | -87% |
| skip: coin is … min old | 91 | -15% | -10% | -33% | -27% | -38% | -45% |
| skip: liquidity only $… | 86 | -53% | -59% | -56% | -83% | -62% | -93% |
| skip: top traders only bought $… | 34 | -26% | -17% | -43% | -100% | -14% | -9% |
| skip: no DEX Screener price yet | 25 | - | - | - | - | - | - |
| skip: market cap $… outside range | 21 | +9% | +16% | -56% | -100% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $51.06 (+2.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
