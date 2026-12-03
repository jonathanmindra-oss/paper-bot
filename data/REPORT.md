# Paper-trading scoreboard

Updated 2026-12-03 13:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.00 (+0.0%) = cash $100.00 + open coins $0.00 (started $100.00)
- Closed trades: 0 | wins 0 | open 0

**Alert scorecard** (166 FOMO alerts logged, 0 bought; 73 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 135 | -15% | -11% | 30% | - | -15% |
| 6 hours | 76 | -3% | -20% | 41% | - | -3% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 74 | -19% | -19% | 27% |
| 1 hour | Not trending | 61 | -10% | -10% | 34% |
| 1 hour | Graduated | 127 | -10% | -10% | 32% |
| 1 hour | Still bonding | 8 | -96% | -100% | 0% |
| 6 hours | Trending | 42 | -4% | -1% | 50% |
| 6 hours | Not trending | 34 | -2% | -23% | 29% |
| 6 hours | Graduated | 73 | +1% | -19% | 42% |
| 6 hours | Still bonding | 3 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 31 | -11% | -22% | 23% |
| 1 hour | Not copycat | 104 | -16% | -6% | 33% |
| 6 hours | Copycat | 15 | +1% | -48% | 27% |
| 6 hours | Not copycat | 61 | -4% | -6% | 44% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 73 | -6% | -15% | -35% | -33% | - | - |
| skip: market cap $… outside range | 50 | +2% | -1% | +7% | +16% | - | - |
| skip: only … top traders still holding | 32 | -12% | -14% | +30% | -13% | - | - |
| skip: liquidity only $… | 29 | -34% | -44% | -18% | -35% | - | - |
| skip: top traders already selling | 26 | -32% | -42% | -17% | -45% | - | - |
| skip: coin is … min old | 25 | -6% | -11% | +1% | -1% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: top traders only bought $… | 2 | +3% | +3% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.46 (-9.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
