# Paper-trading scoreboard

Updated 2026-11-30 04:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $42.74 (-14.5%) = cash $33.29 + open coins $9.45 (started $50.00)
- Closed trades: 4 | wins 1 | open 2
- Profit: -$7.46 | average win +$5.09 | average loss -$4.18
- Profit without the single best trade: -$12.55
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -17% |
| Peepleware | 11-30 03:00 | $4.25 | +25% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |

**Alert scorecard** (274 FOMO alerts logged, 6 bought; 124 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 227 | +10% | -21% | 29% | -1% | +10% |
| 6 hours | 143 | -3% | -54% | 22% | -100% | -3% |
| 24 hours | 6 | -47% | -52% | 0% | -15% | -53% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 75 | +11% | -15% | 28% |
| 1 hour | Not trending | 133 | +13% | -30% | 29% |
| 1 hour | Graduated | 169 | +25% | -12% | 33% |
| 1 hour | Still bonding | 42 | -41% | -100% | 12% |
| 6 hours | Trending | 46 | -1% | -45% | 15% |
| 6 hours | Not trending | 96 | -4% | -71% | 25% |
| 6 hours | Graduated | 116 | +6% | -40% | 25% |
| 6 hours | Still bonding | 27 | -42% | -100% | 7% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 79 | +62% | -21% | 24% |
| 1 hour | Not copycat | 148 | -18% | -22% | 32% |
| 6 hours | Copycat | 68 | +30% | -56% | 25% |
| 6 hours | Not copycat | 75 | -34% | -54% | 19% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 6 | -47% | -52% | 0% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 124 | -24% | -19% | -35% | -31% | - | - |
| skip: top traders already selling | 80 | -40% | -37% | -57% | -80% | -67% | -67% |
| skip: only … top traders still holding | 73 | +116% | -31% | +141% | -79% | -71% | -71% |
| skip: coin is … min old | 49 | -5% | -3% | -25% | -26% | - | - |
| skip: liquidity only $… | 46 | -48% | -50% | -54% | -85% | -42% | -42% |
| skip: top traders only bought $… | 11 | +8% | -0% | -7% | -13% | - | - |
| skip: already holding it | 3 | +16% | +1% | - | - | -16% | -16% |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.37 (+0.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
