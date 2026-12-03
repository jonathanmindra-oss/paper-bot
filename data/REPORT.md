# Paper-trading scoreboard

Updated 2026-12-03 19:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $94.45 (-5.5%) = cash $94.45 + open coins $0.00 (started $100.00)
- Closed trades: 1 | wins 0 | open 0
- Profit: -$5.55 | average win +$0.00 | average loss -$5.55
- Profit without the single best trade: +$0.00
- How trades ended: stop loss 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |

**Alert scorecard** (282 FOMO alerts logged, 1 bought; 113 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 253 | -20% | -16% | 28% | -39% | -20% |
| 6 hours | 140 | -9% | -7% | 44% | - | -9% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 122 | -19% | -18% | 27% |
| 1 hour | Not trending | 131 | -22% | -14% | 30% |
| 1 hour | Graduated | 226 | -12% | -11% | 31% |
| 1 hour | Still bonding | 27 | -91% | -100% | 4% |
| 6 hours | Trending | 76 | -8% | -5% | 46% |
| 6 hours | Not trending | 64 | -11% | -16% | 42% |
| 6 hours | Graduated | 132 | -4% | -2% | 47% |
| 6 hours | Still bonding | 8 | -98% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 79 | -11% | -18% | 24% |
| 1 hour | Not copycat | 174 | -25% | -15% | 30% |
| 6 hours | Copycat | 34 | -16% | -30% | 26% |
| 6 hours | Not copycat | 106 | -7% | -0% | 50% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 113 | -8% | -16% | -31% | -34% | - | - |
| skip: market cap $… outside range | 72 | -1% | -2% | +5% | +6% | - | - |
| skip: only … top traders still holding | 56 | -41% | -36% | -1% | -23% | - | - |
| skip: top traders already selling | 56 | -35% | -29% | -23% | -44% | - | - |
| skip: coin is … min old | 53 | -8% | -11% | -9% | -19% | - | - |
| skip: liquidity only $… | 38 | -26% | -47% | -27% | -46% | - | - |
| skip: top traders only bought $… | 3 | +5% | +6% | +11% | +11% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $46.17 (-7.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
