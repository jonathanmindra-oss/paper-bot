# Paper-trading scoreboard

Updated 2026-12-03 14:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.00 (+0.0%) = cash $100.00 + open coins $0.00 (started $100.00)
- Closed trades: 0 | wins 0 | open 0

**Alert scorecard** (179 FOMO alerts logged, 0 bought; 75 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 144 | -15% | -11% | 31% | - | -15% |
| 6 hours | 79 | -5% | -20% | 41% | - | -5% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 78 | -18% | -18% | 26% |
| 1 hour | Not trending | 66 | -11% | -7% | 36% |
| 1 hour | Graduated | 135 | -9% | -10% | 33% |
| 1 hour | Still bonding | 9 | -96% | -100% | 0% |
| 6 hours | Trending | 45 | -6% | -1% | 49% |
| 6 hours | Not trending | 34 | -2% | -23% | 29% |
| 6 hours | Graduated | 76 | -1% | -19% | 42% |
| 6 hours | Still bonding | 3 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 36 | -11% | -20% | 19% |
| 1 hour | Not copycat | 108 | -16% | -5% | 34% |
| 6 hours | Copycat | 16 | -2% | -51% | 25% |
| 6 hours | Not copycat | 63 | -5% | -6% | 44% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 75 | -6% | -15% | -36% | -35% | - | - |
| skip: market cap $… outside range | 56 | +1% | -1% | +7% | +13% | - | - |
| skip: only … top traders still holding | 36 | -17% | -14% | +30% | -13% | - | - |
| skip: liquidity only $… | 29 | -34% | -44% | -18% | -35% | - | - |
| skip: top traders already selling | 29 | -32% | -42% | -17% | -45% | - | - |
| skip: coin is … min old | 25 | -6% | -10% | -8% | -20% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: top traders only bought $… | 2 | +3% | +3% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $46.08 (-7.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
