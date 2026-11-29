# Paper-trading scoreboard

Updated 2026-11-29 08:29 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $49.22 (-1.6%) = cash $34.62 + open coins $14.60 (started $50.00)
- Closed trades: 2 | wins 1 | open 3
- Profit: -$0.42 | average win +$5.09 | average loss -$5.51
- Profit without the single best trade: -$5.51
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -2% |
| MoonBoy | 11-29 04:32 | $5.00 | -8% |
| MLGKxR8m | 11-29 08:16 | $4.96 | +5% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |

**Alert scorecard** (58 FOMO alerts logged, 5 bought; 4 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 32 | -24% | -7% | 28% | -16% | -25% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 19 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 6 | -34% | -38% | 17% |
| 1 hour | Not trending | 11 | -26% | -50% | 18% |
| 1 hour | Graduated | 12 | -32% | -33% | 17% |
| 1 hour | Still bonding | 4 | -16% | -54% | 25% |
| 6 hours | Trending | 0 | - | - | - |
| 6 hours | Not trending | 0 | - | - | - |
| 6 hours | Graduated | 0 | - | - | - |
| 6 hours | Still bonding | 0 | - | - | - |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2 | -53% | -53% | 0% |
| 1 hour | Not copycat | 30 | -22% | -6% | 30% |
| 6 hours | Copycat | 0 | - | - | - |
| 6 hours | Not copycat | 0 | - | - | - |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: top traders already selling | 21 | -39% | -55% | - | - | - | - |
| skip: liquidity only $… | 10 | -67% | -75% | - | - | - | - |
| skip: only … top traders still holding | 8 | -52% | -60% | - | - | - | - |
| skip: coin is … min old | 7 | +12% | +8% | - | - | - | - |
| skip: top traders only bought $… | 4 | +25% | -1% | - | - | - | - |
| skip: under … FOMO traders | 4 | +1% | +1% | - | - | - | - |
| skip: already holding it | 2 | +0% | +0% | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.13 (-1.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
