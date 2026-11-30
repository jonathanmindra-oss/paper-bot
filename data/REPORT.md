# Paper-trading scoreboard

Updated 2026-11-30 21:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.09 (-29.8%) = cash $31.31 + open coins $3.78 (started $50.00)
- Closed trades: 6 | wins 1 | open 1
- Profit: -$13.69 | average win +$5.09 | average loss -$3.76
- Profit without the single best trade: -$18.78
- How trades ended: stop loss 5, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -24% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |

**Alert scorecard** (465 FOMO alerts logged, 7 bought; 242 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 401 | -18% | -41% | 24% | -18% | -18% |
| 6 hours | 295 | -34% | -78% | 18% | -96% | -33% |
| 24 hours | 160 | -43% | -70% | 11% | -48% | -42% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 116 | -9% | -26% | 25% |
| 1 hour | Not trending | 266 | -22% | -63% | 23% |
| 1 hour | Graduated | 293 | -5% | -26% | 28% |
| 1 hour | Still bonding | 92 | -59% | -100% | 10% |
| 6 hours | Trending | 89 | -27% | -69% | 18% |
| 6 hours | Not trending | 205 | -37% | -83% | 19% |
| 6 hours | Graduated | 228 | -24% | -61% | 22% |
| 6 hours | Still bonding | 67 | -66% | -100% | 4% |
| 24 hours | Trending | 43 | -39% | -64% | 9% |
| 24 hours | Not trending | 98 | -46% | -80% | 13% |
| 24 hours | Graduated | 113 | -36% | -66% | 13% |
| 24 hours | Still bonding | 31 | -72% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 119 | +31% | -20% | 31% |
| 1 hour | Not copycat | 282 | -39% | -58% | 22% |
| 6 hours | Copycat | 83 | +13% | -69% | 23% |
| 6 hours | Not copycat | 212 | -52% | -85% | 17% |
| 24 hours | Copycat | 67 | -29% | -72% | 15% |
| 24 hours | Not copycat | 93 | -52% | -67% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 242 | -15% | -15% | -30% | -29% | -39% | -33% |
| skip: only … top traders still holding | 123 | +23% | -68% | +3% | -84% | +5% | -74% |
| skip: top traders already selling | 119 | -45% | -51% | -65% | -80% | -74% | -79% |
| skip: liquidity only $… | 70 | -58% | -90% | -55% | -86% | -54% | -93% |
| skip: coin is … min old | 68 | -14% | -4% | -31% | -26% | -37% | -52% |
| skip: top traders only bought $… | 31 | -24% | -10% | +39% | -10% | -19% | -13% |
| skip: no DEX Screener price yet | 18 | - | - | - | - | - | - |
| skip: market cap $… outside range | 17 | +10% | +17% | -1% | -1% | -7% | -7% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.42 (-1.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
