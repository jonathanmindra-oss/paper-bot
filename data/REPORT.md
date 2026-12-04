# Paper-trading scoreboard

Updated 2026-12-04 10:40 UTC. Fake money only.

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

**Alert scorecard** (555 FOMO alerts logged, 2 bought; 257 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 540 | -18% | -15% | 31% | +79% | -18% |
| 6 hours | 460 | -32% | -34% | 28% | -0% | -32% |
| 24 hours | 107 | -17% | -31% | 22% | - | -17% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 228 | -15% | -17% | 25% |
| 1 hour | Not trending | 312 | -19% | -14% | 34% |
| 1 hour | Graduated | 463 | -10% | -11% | 32% |
| 1 hour | Still bonding | 77 | -62% | -100% | 22% |
| 6 hours | Trending | 202 | -32% | -33% | 26% |
| 6 hours | Not trending | 258 | -31% | -34% | 30% |
| 6 hours | Graduated | 387 | -23% | -23% | 32% |
| 6 hours | Still bonding | 73 | -74% | -100% | 10% |
| 24 hours | Trending | 61 | -14% | -28% | 18% |
| 24 hours | Not trending | 46 | -21% | -38% | 28% |
| 24 hours | Graduated | 102 | -13% | -27% | 24% |
| 24 hours | Still bonding | 5 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 178 | -8% | -9% | 35% |
| 1 hour | Not copycat | 362 | -22% | -24% | 28% |
| 6 hours | Copycat | 160 | -24% | -22% | 29% |
| 6 hours | Not copycat | 300 | -36% | -40% | 28% |
| 24 hours | Copycat | 20 | -51% | -82% | 10% |
| 24 hours | Not copycat | 87 | -10% | -24% | 25% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 257 | -12% | -18% | -41% | -45% | -46% | -60% |
| skip: top traders already selling | 139 | -30% | -28% | -52% | -70% | -57% | -63% |
| skip: only … top traders still holding | 115 | -52% | -71% | -50% | -70% | +16% | -48% |
| skip: market cap $… outside range | 109 | +0% | -1% | +7% | +5% | -6% | -7% |
| skip: coin is … min old | 86 | -4% | -7% | -15% | -11% | +40% | +3% |
| skip: liquidity only $… | 83 | +7% | -40% | -51% | -57% | -56% | -64% |
| skip: top traders only bought $… | 15 | +0% | +1% | +4% | +4% | +18% | +18% |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.90 (-8.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
