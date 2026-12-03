# Paper-trading scoreboard

Updated 2026-12-03 07:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.00 (+0.0%) = cash $100.00 + open coins $0.00 (started $100.00)
- Closed trades: 0 | wins 0 | open 0

**Alert scorecard** (79 FOMO alerts logged, 0 bought; 30 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 53 | -17% | -23% | 21% | - | -17% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 30 | -35% | -30% | 7% |
| 1 hour | Not trending | 23 | +7% | -5% | 39% |
| 1 hour | Graduated | 51 | -14% | -23% | 22% |
| 1 hour | Still bonding | 2 | -100% | -100% | 0% |
| 6 hours | Trending | 0 | - | - | - |
| 6 hours | Not trending | 0 | - | - | - |
| 6 hours | Graduated | 0 | - | - | - |
| 6 hours | Still bonding | 0 | - | - | - |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 8 | +30% | -32% | 38% |
| 1 hour | Not copycat | 45 | -25% | -23% | 18% |
| 6 hours | Copycat | 0 | - | - | - |
| 6 hours | Not copycat | 0 | - | - | - |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 30 | -37% | -41% | - | - | - | - |
| skip: liquidity only $… | 22 | -41% | -44% | - | - | - | - |
| skip: top traders already selling | 20 | -19% | -44% | - | - | - | - |
| skip: only … top traders still holding | 14 | +15% | +2% | - | - | - | - |
| skip: coin is … min old | 11 | -9% | -16% | - | - | - | - |
| skip: market cap $… outside range | 11 | -16% | -22% | - | - | - | - |
| skip: no DEX Screener price yet | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $47.06 (-5.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
