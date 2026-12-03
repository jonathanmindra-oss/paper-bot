# Paper-trading scoreboard

Updated 2026-12-03 19:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $94.45 (-5.5%) = cash $94.45 + open coins $0.00 (started $100.00)
- Closed trades: 1 | wins 0 | open 0
- Profit: -$5.55 | average win +$0.00 | average loss -$5.55
- Profit without the single best trade: +$0.00
- How trades ended: stop loss 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |

**Alert scorecard** (298 FOMO alerts logged, 1 bought; 113 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 267 | -19% | -15% | 30% | -39% | -19% |
| 6 hours | 157 | -12% | -8% | 42% | - | -12% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 127 | -17% | -18% | 28% |
| 1 hour | Not trending | 140 | -21% | -12% | 33% |
| 1 hour | Graduated | 235 | -11% | -11% | 32% |
| 1 hour | Still bonding | 32 | -79% | -100% | 16% |
| 6 hours | Trending | 79 | -8% | -6% | 44% |
| 6 hours | Not trending | 78 | -16% | -16% | 40% |
| 6 hours | Graduated | 142 | -3% | -3% | 46% |
| 6 hours | Still bonding | 15 | -99% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 85 | -10% | -16% | 28% |
| 1 hour | Not copycat | 182 | -24% | -13% | 31% |
| 6 hours | Copycat | 41 | -10% | -21% | 32% |
| 6 hours | Not copycat | 116 | -13% | -3% | 46% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 113 | -10% | -19% | -31% | -33% | - | - |
| skip: market cap $… outside range | 75 | -0% | -1% | +7% | +6% | - | - |
| skip: coin is … min old | 62 | -8% | -11% | -9% | -18% | - | - |
| skip: only … top traders still holding | 57 | -41% | -37% | -22% | -38% | - | - |
| skip: top traders already selling | 57 | -29% | -28% | -23% | -44% | - | - |
| skip: liquidity only $… | 40 | -26% | -47% | -30% | -46% | - | - |
| skip: top traders only bought $… | 3 | +5% | +6% | +11% | +11% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.81 (-8.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
