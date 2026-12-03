# Paper-trading scoreboard

Updated 2026-12-03 13:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.00 (+0.0%) = cash $100.00 + open coins $0.00 (started $100.00)
- Closed trades: 0 | wins 0 | open 0

**Alert scorecard** (156 FOMO alerts logged, 0 bought; 69 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 127 | -15% | -14% | 29% | - | -15% |
| 6 hours | 66 | -3% | -20% | 39% | - | -3% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 68 | -20% | -20% | 25% |
| 1 hour | Not trending | 59 | -10% | -10% | 34% |
| 1 hour | Graduated | 119 | -10% | -10% | 31% |
| 1 hour | Still bonding | 8 | -96% | -100% | 0% |
| 6 hours | Trending | 36 | -6% | -10% | 47% |
| 6 hours | Not trending | 30 | +1% | -21% | 30% |
| 6 hours | Graduated | 63 | +2% | -19% | 41% |
| 6 hours | Still bonding | 3 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 27 | -12% | -24% | 19% |
| 1 hour | Not copycat | 100 | -16% | -8% | 32% |
| 6 hours | Copycat | 12 | +2% | -57% | 25% |
| 6 hours | Not copycat | 54 | -4% | -10% | 43% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 69 | -6% | -17% | -35% | -33% | - | - |
| skip: market cap $… outside range | 46 | +3% | -1% | +4% | +12% | - | - |
| skip: only … top traders still holding | 28 | -12% | -14% | +43% | -6% | - | - |
| skip: liquidity only $… | 27 | -34% | -43% | -21% | -33% | - | - |
| skip: top traders already selling | 26 | -32% | -42% | -17% | -45% | - | - |
| skip: coin is … min old | 25 | -9% | -11% | +0% | -11% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: top traders only bought $… | 2 | +3% | +3% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $44.76 (-10.5%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
