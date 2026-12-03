# Paper-trading scoreboard

Updated 2026-12-03 11:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.00 (+0.0%) = cash $100.00 + open coins $0.00 (started $100.00)
- Closed trades: 0 | wins 0 | open 0

**Alert scorecard** (124 FOMO alerts logged, 0 bought; 66 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 103 | -16% | -17% | 28% | - | -16% |
| 6 hours | 12 | +16% | -25% | 42% | - | +16% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 58 | -23% | -23% | 22% |
| 1 hour | Not trending | 45 | -6% | -10% | 36% |
| 1 hour | Graduated | 98 | -11% | -15% | 30% |
| 1 hour | Still bonding | 5 | -100% | -100% | 0% |
| 6 hours | Trending | 9 | +45% | +13% | 56% |
| 6 hours | Not trending | 3 | -71% | -65% | 0% |
| 6 hours | Graduated | 11 | +26% | -1% | 45% |
| 6 hours | Still bonding | 1 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 20 | -11% | -39% | 25% |
| 1 hour | Not copycat | 83 | -17% | -11% | 29% |
| 6 hours | Copycat | 2 | -57% | -57% | 0% |
| 6 hours | Not copycat | 10 | +30% | +6% | 50% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 66 | -7% | -19% | -27% | -26% | - | - |
| skip: market cap $… outside range | 32 | +5% | +1% | - | - | - | - |
| skip: liquidity only $… | 24 | -32% | -41% | +9% | +18% | - | - |
| skip: top traders already selling | 24 | -34% | -46% | -65% | -65% | - | - |
| skip: coin is … min old | 21 | -9% | -16% | -25% | -25% | - | - |
| skip: only … top traders still holding | 20 | -1% | -8% | +85% | -48% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: top traders only bought $… | 1 | +1% | +1% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.06 (-9.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
