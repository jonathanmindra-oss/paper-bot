# Paper-trading scoreboard

Updated 2026-11-30 08:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.34 (-21.3%) = cash $35.33 + open coins $4.01 (started $50.00)
- Closed trades: 5 | wins 1 | open 1
- Profit: -$9.67 | average win +$5.09 | average loss -$3.69
- Profit without the single best trade: -$14.76
- How trades ended: stop loss 4, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -19% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |

**Alert scorecard** (307 FOMO alerts logged, 6 bought; 145 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 284 | -5% | -34% | 24% | -1% | -5% |
| 6 hours | 184 | -15% | -62% | 21% | -100% | -14% |
| 24 hours | 57 | -60% | -70% | 4% | -48% | -61% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 92 | -1% | -25% | 25% |
| 1 hour | Not trending | 173 | -6% | -52% | 23% |
| 1 hour | Graduated | 206 | +10% | -22% | 28% |
| 1 hour | Still bonding | 62 | -52% | -100% | 10% |
| 6 hours | Trending | 62 | -16% | -51% | 15% |
| 6 hours | Not trending | 121 | -14% | -69% | 25% |
| 6 hours | Graduated | 150 | -6% | -46% | 25% |
| 6 hours | Still bonding | 34 | -52% | -100% | 6% |
| 24 hours | Trending | 10 | -55% | -46% | 10% |
| 24 hours | Not trending | 29 | -78% | -90% | 0% |
| 24 hours | Graduated | 29 | -61% | -66% | 3% |
| 24 hours | Still bonding | 12 | -91% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 79 | +62% | -21% | 24% |
| 1 hour | Not copycat | 205 | -31% | -49% | 24% |
| 6 hours | Copycat | 79 | +17% | -69% | 23% |
| 6 hours | Not copycat | 105 | -38% | -59% | 20% |
| 24 hours | Copycat | 16 | -66% | -75% | 0% |
| 24 hours | Not copycat | 41 | -58% | -66% | 5% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 145 | -22% | -18% | -36% | -37% | -15% | -15% |
| skip: only … top traders still holding | 90 | +50% | -60% | +78% | -82% | -79% | -74% |
| skip: top traders already selling | 89 | -44% | -49% | -61% | -78% | -74% | -79% |
| skip: liquidity only $… | 51 | -56% | -89% | -51% | -84% | -69% | -95% |
| skip: coin is … min old | 49 | -5% | -3% | -20% | -23% | -21% | -12% |
| skip: top traders only bought $… | 13 | +43% | +0% | -5% | -12% | -25% | -17% |
| skip: already holding it | 3 | +16% | +1% | - | - | -13% | -13% |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.02 (+0.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
