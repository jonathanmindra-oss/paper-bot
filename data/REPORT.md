# Paper-trading scoreboard

Updated 2026-11-30 11:10 UTC. Fake money only.

**Problem: the memes bot failed on its last run (2026-11-30 11:10 UTC): HTTPError: HTTP Error 429: Too Many Requests. Last good run: 2026-11-30 11:05.**

## Meme coins (copying FOMO top traders)

- Account value: $39.43 (-21.1%) = cash $35.33 + open coins $4.10 (started $50.00)
- Closed trades: 5 | wins 1 | open 1
- Profit: -$9.67 | average win +$5.09 | average loss -$3.69
- Profit without the single best trade: -$14.76
- How trades ended: stop loss 4, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -17% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |

**Alert scorecard** (312 FOMO alerts logged, 6 bought; 158 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 289 | -6% | -35% | 24% | -1% | -6% |
| 6 hours | 245 | -30% | -76% | 18% | -94% | -29% |
| 24 hours | 60 | -56% | -68% | 5% | -48% | -57% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 92 | -1% | -25% | 25% |
| 1 hour | Not trending | 178 | -8% | -53% | 22% |
| 1 hour | Graduated | 209 | +9% | -22% | 27% |
| 1 hour | Still bonding | 64 | -53% | -100% | 9% |
| 6 hours | Trending | 78 | -29% | -71% | 14% |
| 6 hours | Not trending | 166 | -30% | -78% | 20% |
| 6 hours | Graduated | 194 | -20% | -59% | 22% |
| 6 hours | Still bonding | 51 | -68% | -100% | 4% |
| 24 hours | Trending | 10 | -55% | -46% | 10% |
| 24 hours | Not trending | 32 | -70% | -90% | 3% |
| 24 hours | Graduated | 32 | -54% | -65% | 6% |
| 24 hours | Still bonding | 12 | -91% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 80 | +61% | -21% | 24% |
| 1 hour | Not copycat | 209 | -32% | -50% | 24% |
| 6 hours | Copycat | 79 | +17% | -69% | 23% |
| 6 hours | Not copycat | 166 | -52% | -83% | 16% |
| 24 hours | Copycat | 17 | -68% | -79% | 0% |
| 24 hours | Not copycat | 43 | -52% | -65% | 7% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 158 | -20% | -14% | -43% | -45% | -13% | -15% |
| skip: only … top traders still holding | 92 | +50% | -60% | +14% | -83% | -71% | -73% |
| skip: top traders already selling | 90 | -45% | -50% | -66% | -80% | -74% | -79% |
| skip: liquidity only $… | 52 | -57% | -92% | -60% | -93% | -72% | -93% |
| skip: coin is … min old | 50 | -5% | -4% | -23% | -24% | -2% | -11% |
| skip: top traders only bought $… | 13 | +31% | -0% | -4% | -10% | -25% | -17% |
| skip: already holding it | 3 | +16% | +1% | -89% | -89% | -13% | -13% |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.15 (+0.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
