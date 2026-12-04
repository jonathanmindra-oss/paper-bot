# Paper-trading scoreboard

Updated 2026-12-04 07:10 UTC. Fake money only.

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

**Alert scorecard** (528 FOMO alerts logged, 2 bought; 244 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 492 | -16% | -14% | 32% | +79% | -16% |
| 6 hours | 413 | -33% | -36% | 26% | -0% | -33% |
| 24 hours | 60 | -18% | -32% | 25% | - | -18% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 211 | -15% | -18% | 26% |
| 1 hour | Not trending | 281 | -16% | -11% | 36% |
| 1 hour | Graduated | 416 | -7% | -10% | 33% |
| 1 hour | Still bonding | 76 | -61% | -100% | 22% |
| 6 hours | Trending | 190 | -32% | -36% | 25% |
| 6 hours | Not trending | 223 | -33% | -36% | 27% |
| 6 hours | Graduated | 349 | -26% | -27% | 29% |
| 6 hours | Still bonding | 64 | -71% | -100% | 11% |
| 24 hours | Trending | 32 | -28% | -40% | 16% |
| 24 hours | Not trending | 28 | -5% | -17% | 36% |
| 24 hours | Graduated | 57 | -13% | -28% | 26% |
| 24 hours | Still bonding | 3 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 165 | -7% | -10% | 35% |
| 1 hour | Not copycat | 327 | -20% | -21% | 30% |
| 6 hours | Copycat | 141 | -26% | -32% | 23% |
| 6 hours | Not copycat | 272 | -36% | -39% | 28% |
| 24 hours | Copycat | 10 | -29% | -48% | 10% |
| 24 hours | Not copycat | 50 | -15% | -29% | 28% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 244 | -14% | -19% | -35% | -36% | -46% | -81% |
| skip: top traders already selling | 134 | -28% | -28% | -56% | -70% | -51% | -56% |
| skip: only … top traders still holding | 111 | -50% | -58% | -47% | -65% | +57% | -42% |
| skip: market cap $… outside range | 98 | +0% | -1% | +5% | +4% | -6% | -12% |
| skip: coin is … min old | 83 | -4% | -7% | -16% | -13% | +7% | +7% |
| skip: liquidity only $… | 80 | +8% | -40% | -49% | -55% | -49% | -45% |
| skip: top traders only bought $… | 14 | +0% | +1% | +2% | +2% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.66 (-8.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
