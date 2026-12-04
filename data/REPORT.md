# Paper-trading scoreboard

Updated 2026-12-04 13:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $120.34 (+20.3%) = cash $107.01 + open coins $13.33 (started $100.00)
- Closed trades: 2 | wins 1 | open 1
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | +13% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (584 FOMO alerts logged, 3 bought; 270 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 558 | -17% | -15% | 31% | +79% | -18% |
| 6 hours | 522 | -32% | -38% | 29% | -0% | -33% |
| 24 hours | 152 | -20% | -27% | 24% | - | -20% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 238 | -14% | -15% | 26% |
| 1 hour | Not trending | 320 | -20% | -14% | 34% |
| 1 hour | Graduated | 479 | -10% | -10% | 32% |
| 1 hour | Still bonding | 79 | -62% | -100% | 22% |
| 6 hours | Trending | 222 | -26% | -30% | 29% |
| 6 hours | Not trending | 300 | -37% | -46% | 28% |
| 6 hours | Graduated | 446 | -25% | -26% | 32% |
| 6 hours | Still bonding | 76 | -75% | -100% | 9% |
| 24 hours | Trending | 78 | -12% | -27% | 18% |
| 24 hours | Not trending | 74 | -28% | -28% | 30% |
| 24 hours | Graduated | 138 | -12% | -20% | 26% |
| 24 hours | Still bonding | 14 | -99% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 179 | -8% | -10% | 35% |
| 1 hour | Not copycat | 379 | -22% | -22% | 29% |
| 6 hours | Copycat | 167 | -24% | -22% | 29% |
| 6 hours | Not copycat | 355 | -36% | -46% | 28% |
| 24 hours | Copycat | 38 | -43% | -36% | 8% |
| 24 hours | Not copycat | 114 | -13% | -19% | 29% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 270 | -12% | -18% | -38% | -43% | -48% | -61% |
| skip: top traders already selling | 139 | -30% | -28% | -52% | -71% | -57% | -63% |
| skip: only … top traders still holding | 120 | -52% | -71% | -56% | -82% | -20% | -60% |
| skip: market cap $… outside range | 117 | -0% | -1% | +7% | +5% | -8% | -7% |
| skip: coin is … min old | 91 | -4% | -7% | -13% | -9% | +34% | +3% |
| skip: liquidity only $… | 90 | +6% | -36% | -45% | -61% | -60% | -66% |
| skip: top traders only bought $… | 17 | +0% | +1% | +4% | +4% | +1% | +1% |
| skip: no DEX Screener price yet | 4 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.98 (-8.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
