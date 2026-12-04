# Paper-trading scoreboard

Updated 2026-12-04 05:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $118.90 (+18.9%) = cash $118.90 + open coins $0.00 (started $100.00)
- Closed trades: 2 | wins 1 | open 0
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (486 FOMO alerts logged, 2 bought; 235 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 451 | -20% | -14% | 31% | +79% | -21% |
| 6 hours | 369 | -31% | -32% | 28% | -0% | -31% |
| 24 hours | 5 | -55% | -58% | 0% | - | -55% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 201 | -16% | -18% | 25% |
| 1 hour | Not trending | 250 | -24% | -11% | 35% |
| 1 hour | Graduated | 381 | -12% | -10% | 32% |
| 1 hour | Still bonding | 70 | -66% | -100% | 23% |
| 6 hours | Trending | 169 | -30% | -31% | 28% |
| 6 hours | Not trending | 200 | -32% | -33% | 29% |
| 6 hours | Graduated | 311 | -23% | -21% | 32% |
| 6 hours | Still bonding | 58 | -74% | -100% | 12% |
| 24 hours | Trending | 4 | -55% | -62% | 0% |
| 24 hours | Not trending | 1 | -51% | -51% | 0% |
| 24 hours | Graduated | 5 | -55% | -58% | 0% |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 159 | -7% | -10% | 34% |
| 1 hour | Not copycat | 292 | -27% | -21% | 29% |
| 6 hours | Copycat | 117 | -23% | -22% | 26% |
| 6 hours | Not copycat | 252 | -35% | -35% | 29% |
| 24 hours | Copycat | 1 | -51% | -51% | 0% |
| 24 hours | Not copycat | 4 | -55% | -62% | 0% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 235 | -12% | -19% | -33% | -32% | -37% | -54% |
| skip: top traders already selling | 115 | -26% | -28% | -55% | -72% | - | - |
| skip: only … top traders still holding | 102 | -48% | -52% | -50% | -79% | -51% | -51% |
| skip: market cap $… outside range | 96 | -0% | -1% | +5% | +5% | - | - |
| skip: coin is … min old | 80 | -4% | -7% | -15% | -10% | -58% | -58% |
| skip: liquidity only $… | 73 | -29% | -47% | -48% | -55% | -54% | -65% |
| skip: top traders only bought $… | 12 | +2% | +2% | +4% | +3% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.82 (-8.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
