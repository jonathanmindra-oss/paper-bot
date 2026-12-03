# Paper-trading scoreboard

Updated 2026-12-03 11:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.00 (+0.0%) = cash $100.00 + open coins $0.00 (started $100.00)
- Closed trades: 0 | wins 0 | open 0

**Alert scorecard** (123 FOMO alerts logged, 0 bought; 65 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 101 | -16% | -18% | 28% | - | -16% |
| 6 hours | 9 | +31% | -48% | 44% | - | +31% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 57 | -23% | -24% | 23% |
| 1 hour | Not trending | 44 | -7% | -10% | 34% |
| 1 hour | Graduated | 96 | -12% | -16% | 29% |
| 1 hour | Still bonding | 5 | -100% | -100% | 0% |
| 6 hours | Trending | 7 | +56% | +24% | 57% |
| 6 hours | Not trending | 2 | -57% | -57% | 0% |
| 6 hours | Graduated | 9 | +31% | -48% | 44% |
| 6 hours | Still bonding | 0 | - | - | - |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 20 | -11% | -39% | 25% |
| 1 hour | Not copycat | 81 | -17% | -15% | 28% |
| 6 hours | Copycat | 2 | -57% | -57% | 0% |
| 6 hours | Not copycat | 7 | +56% | +24% | 57% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 65 | -7% | -19% | -27% | -26% | - | - |
| skip: market cap $… outside range | 31 | +5% | +1% | - | - | - | - |
| skip: liquidity only $… | 24 | -32% | -41% | +8% | +24% | - | - |
| skip: top traders already selling | 24 | -34% | -46% | -65% | -65% | - | - |
| skip: coin is … min old | 21 | -9% | -16% | -49% | -49% | - | - |
| skip: only … top traders still holding | 20 | -1% | -8% | +177% | +177% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: top traders only bought $… | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.14 (-9.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
