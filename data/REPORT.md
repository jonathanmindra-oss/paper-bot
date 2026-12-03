# Paper-trading scoreboard

Updated 2026-12-03 11:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.00 (+0.0%) = cash $100.00 + open coins $0.00 (started $100.00)
- Closed trades: 0 | wins 0 | open 0

**Alert scorecard** (126 FOMO alerts logged, 0 bought; 66 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 112 | -15% | -13% | 29% | - | -15% |
| 6 hours | 27 | +8% | -1% | 48% | - | +8% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 64 | -21% | -20% | 23% |
| 1 hour | Not trending | 48 | -6% | -5% | 38% |
| 1 hour | Graduated | 107 | -11% | -10% | 31% |
| 1 hour | Still bonding | 5 | -100% | -100% | 0% |
| 6 hours | Trending | 20 | +20% | +1% | 55% |
| 6 hours | Not trending | 7 | -27% | -23% | 29% |
| 6 hours | Graduated | 26 | +12% | -1% | 50% |
| 6 hours | Still bonding | 1 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 20 | -11% | -39% | 25% |
| 1 hour | Not copycat | 92 | -15% | -10% | 30% |
| 6 hours | Copycat | 4 | -39% | -35% | 0% |
| 6 hours | Not copycat | 23 | +16% | +1% | 57% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 66 | -7% | -19% | -31% | -28% | - | - |
| skip: market cap $… outside range | 34 | +4% | -0% | - | - | - | - |
| skip: liquidity only $… | 24 | -32% | -41% | +4% | +10% | - | - |
| skip: top traders already selling | 24 | -34% | -46% | -23% | -22% | - | - |
| skip: coin is … min old | 21 | -8% | -11% | +13% | +2% | - | - |
| skip: only … top traders still holding | 20 | -1% | -8% | +36% | -18% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: top traders only bought $… | 1 | +1% | +1% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.02 (-10.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
