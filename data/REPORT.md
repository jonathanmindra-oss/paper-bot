# Paper-trading scoreboard

Updated 2026-12-03 16:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $94.45 (-5.5%) = cash $94.45 + open coins $0.00 (started $100.00)
- Closed trades: 1 | wins 0 | open 0
- Profit: -$5.55 | average win +$0.00 | average loss -$5.55
- Profit without the single best trade: +$0.00
- How trades ended: stop loss 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |

**Alert scorecard** (224 FOMO alerts logged, 1 bought; 88 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 201 | -20% | -14% | 28% | -39% | -20% |
| 6 hours | 101 | -9% | -19% | 39% | - | -9% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 94 | -18% | -18% | 27% |
| 1 hour | Not trending | 107 | -21% | -14% | 29% |
| 1 hour | Graduated | 180 | -11% | -11% | 31% |
| 1 hour | Still bonding | 21 | -98% | -100% | 0% |
| 6 hours | Trending | 57 | -8% | -6% | 46% |
| 6 hours | Not trending | 44 | -11% | -23% | 30% |
| 6 hours | Graduated | 96 | -4% | -15% | 41% |
| 6 hours | Still bonding | 5 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 54 | -11% | -18% | 19% |
| 1 hour | Not copycat | 147 | -23% | -10% | 31% |
| 6 hours | Copycat | 20 | -16% | -60% | 20% |
| 6 hours | Not copycat | 81 | -7% | -6% | 43% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 88 | -1% | -10% | -30% | -33% | - | - |
| skip: market cap $… outside range | 63 | -1% | -2% | +5% | +8% | - | - |
| skip: only … top traders still holding | 42 | -36% | -22% | +13% | -22% | - | - |
| skip: top traders already selling | 42 | -39% | -42% | -24% | -45% | - | - |
| skip: coin is … min old | 38 | -9% | -11% | -7% | -20% | - | - |
| skip: liquidity only $… | 32 | -26% | -47% | -23% | -42% | - | - |
| skip: top traders only bought $… | 3 | +3% | +3% | - | - | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $47.44 (-5.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
