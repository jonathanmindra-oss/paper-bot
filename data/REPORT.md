# Paper-trading scoreboard

Updated 2026-12-04 08:30 UTC. Fake money only.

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

**Alert scorecard** (543 FOMO alerts logged, 2 bought; 246 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 521 | -18% | -15% | 30% | +79% | -18% |
| 6 hours | 433 | -31% | -34% | 28% | -0% | -32% |
| 24 hours | 83 | -25% | -43% | 24% | - | -25% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 222 | -15% | -18% | 25% |
| 1 hour | Not trending | 299 | -20% | -14% | 34% |
| 1 hour | Graduated | 445 | -10% | -11% | 31% |
| 1 hour | Still bonding | 76 | -61% | -100% | 22% |
| 6 hours | Trending | 197 | -31% | -34% | 26% |
| 6 hours | Not trending | 236 | -31% | -34% | 30% |
| 6 hours | Graduated | 365 | -24% | -23% | 32% |
| 6 hours | Still bonding | 68 | -73% | -100% | 10% |
| 24 hours | Trending | 47 | -33% | -43% | 17% |
| 24 hours | Not trending | 36 | -15% | -38% | 33% |
| 24 hours | Graduated | 80 | -22% | -40% | 25% |
| 24 hours | Still bonding | 3 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 167 | -8% | -10% | 34% |
| 1 hour | Not copycat | 354 | -22% | -24% | 28% |
| 6 hours | Copycat | 152 | -26% | -25% | 26% |
| 6 hours | Not copycat | 281 | -34% | -36% | 29% |
| 24 hours | Copycat | 17 | -43% | -60% | 12% |
| 24 hours | Not copycat | 66 | -21% | -36% | 27% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 246 | -13% | -19% | -37% | -37% | -45% | -38% |
| skip: top traders already selling | 136 | -29% | -28% | -56% | -70% | -56% | -62% |
| skip: only … top traders still holding | 114 | -53% | -71% | -47% | -65% | +31% | -38% |
| skip: market cap $… outside range | 104 | +0% | -1% | +7% | +5% | -0% | -3% |
| skip: coin is … min old | 85 | -5% | -7% | -15% | -11% | -11% | +3% |
| skip: liquidity only $… | 81 | +6% | -41% | -49% | -56% | -55% | -62% |
| skip: top traders only bought $… | 15 | +0% | +1% | +4% | +4% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $44.82 (-10.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
