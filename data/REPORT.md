# Paper-trading scoreboard

Updated 2026-11-30 04:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $40.72 (-18.6%) = cash $33.29 + open coins $7.43 (started $50.00)
- Closed trades: 4 | wins 1 | open 2
- Profit: -$7.46 | average win +$5.09 | average loss -$4.18
- Profit without the single best trade: -$12.55
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -18% |
| Peepleware | 11-30 03:00 | $4.25 | -21% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |

**Alert scorecard** (284 FOMO alerts logged, 6 bought; 126 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 235 | +7% | -22% | 28% | -1% | +8% |
| 6 hours | 152 | -6% | -61% | 22% | -100% | -6% |
| 24 hours | 12 | -37% | -38% | 8% | -14% | -45% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 79 | +7% | -19% | 27% |
| 1 hour | Not trending | 137 | +11% | -31% | 28% |
| 1 hour | Graduated | 173 | +24% | -12% | 32% |
| 1 hour | Still bonding | 46 | -45% | -100% | 11% |
| 6 hours | Trending | 55 | -10% | -51% | 16% |
| 6 hours | Not trending | 96 | -4% | -71% | 25% |
| 6 hours | Graduated | 125 | +1% | -45% | 25% |
| 6 hours | Still bonding | 27 | -42% | -100% | 7% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 79 | +62% | -21% | 24% |
| 1 hour | Not copycat | 156 | -20% | -26% | 30% |
| 6 hours | Copycat | 74 | +22% | -69% | 23% |
| 6 hours | Not copycat | 78 | -33% | -53% | 21% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 12 | -37% | -38% | 8% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 126 | -25% | -20% | -35% | -34% | - | - |
| skip: top traders already selling | 81 | -40% | -38% | -60% | -78% | -67% | -67% |
| skip: only … top traders still holding | 80 | +104% | -34% | +141% | -79% | -72% | -72% |
| skip: coin is … min old | 49 | -5% | -3% | -24% | -26% | - | - |
| skip: liquidity only $… | 48 | -51% | -52% | -51% | -84% | -34% | -42% |
| skip: top traders only bought $… | 11 | +8% | -0% | -7% | -13% | - | - |
| skip: already holding it | 3 | +16% | +1% | - | - | -13% | -13% |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.49 (+1.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
