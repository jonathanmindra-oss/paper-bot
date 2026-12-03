# Paper-trading scoreboard

Updated 2026-12-03 14:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.00 (+0.0%) = cash $100.00 + open coins $0.00 (started $100.00)
- Closed trades: 0 | wins 0 | open 0

**Alert scorecard** (186 FOMO alerts logged, 0 bought; 75 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 156 | -18% | -11% | 29% | - | -18% |
| 6 hours | 84 | -6% | -20% | 40% | - | -6% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 79 | -18% | -18% | 25% |
| 1 hour | Not trending | 77 | -17% | -10% | 32% |
| 1 hour | Graduated | 141 | -9% | -10% | 32% |
| 1 hour | Still bonding | 15 | -98% | -100% | 0% |
| 6 hours | Trending | 48 | -7% | -1% | 50% |
| 6 hours | Not trending | 36 | -4% | -23% | 28% |
| 6 hours | Graduated | 81 | -2% | -19% | 42% |
| 6 hours | Still bonding | 3 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 40 | -11% | -19% | 18% |
| 1 hour | Not copycat | 116 | -20% | -8% | 33% |
| 6 hours | Copycat | 17 | -4% | -48% | 24% |
| 6 hours | Not copycat | 67 | -6% | -6% | 45% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 75 | -6% | -15% | -32% | -34% | - | - |
| skip: market cap $… outside range | 59 | +0% | -2% | +8% | +16% | - | - |
| skip: only … top traders still holding | 36 | -30% | -20% | +26% | -17% | - | - |
| skip: liquidity only $… | 31 | -37% | -44% | -20% | -39% | - | - |
| skip: top traders already selling | 29 | -32% | -42% | -20% | -51% | - | - |
| skip: coin is … min old | 27 | -6% | -10% | -7% | -11% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: top traders only bought $… | 2 | +3% | +3% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $46.39 (-7.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
