# Paper-trading scoreboard

Updated 2026-12-03 11:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.00 (+0.0%) = cash $100.00 + open coins $0.00 (started $100.00)
- Closed trades: 0 | wins 0 | open 0

**Alert scorecard** (126 FOMO alerts logged, 0 bought; 66 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 108 | -15% | -15% | 28% | - | -15% |
| 6 hours | 21 | +7% | -1% | 48% | - | +7% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 62 | -22% | -21% | 23% |
| 1 hour | Not trending | 46 | -6% | -8% | 35% |
| 1 hour | Graduated | 103 | -11% | -11% | 29% |
| 1 hour | Still bonding | 5 | -100% | -100% | 0% |
| 6 hours | Trending | 15 | +25% | +1% | 60% |
| 6 hours | Not trending | 6 | -38% | -36% | 17% |
| 6 hours | Graduated | 20 | +12% | -1% | 50% |
| 6 hours | Still bonding | 1 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 20 | -11% | -39% | 25% |
| 1 hour | Not copycat | 88 | -16% | -10% | 28% |
| 6 hours | Copycat | 3 | -45% | -48% | 0% |
| 6 hours | Not copycat | 18 | +16% | +1% | 56% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 66 | -7% | -19% | -32% | -31% | - | - |
| skip: market cap $… outside range | 34 | +4% | -1% | - | - | - | - |
| skip: liquidity only $… | 24 | -32% | -41% | +6% | +10% | - | - |
| skip: top traders already selling | 24 | -34% | -46% | -44% | -44% | - | - |
| skip: coin is … min old | 21 | -8% | -13% | -15% | -1% | - | - |
| skip: only … top traders still holding | 20 | -1% | -8% | +36% | -18% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: top traders only bought $… | 1 | +1% | +1% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.16 (-9.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
