# Paper-trading scoreboard

Updated 2026-12-03 14:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $96.91 (-3.1%) = cash $90.00 + open coins $6.91 (started $100.00)
- Closed trades: 0 | wins 0 | open 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| LMEOW | 12-03 14:40 | $10.00 | -31% |

**Alert scorecard** (196 FOMO alerts logged, 1 bought; 78 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 161 | -19% | -13% | 28% | - | -19% |
| 6 hours | 86 | -5% | -20% | 42% | - | -5% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 80 | -18% | -18% | 25% |
| 1 hour | Not trending | 81 | -19% | -10% | 31% |
| 1 hour | Graduated | 146 | -10% | -10% | 31% |
| 1 hour | Still bonding | 15 | -98% | -100% | 0% |
| 6 hours | Trending | 50 | -6% | +0% | 52% |
| 6 hours | Not trending | 36 | -4% | -23% | 28% |
| 6 hours | Graduated | 83 | -2% | -19% | 43% |
| 6 hours | Still bonding | 3 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 42 | -11% | -19% | 17% |
| 1 hour | Not copycat | 119 | -21% | -10% | 32% |
| 6 hours | Copycat | 17 | -4% | -48% | 24% |
| 6 hours | Not copycat | 69 | -6% | -2% | 46% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 78 | -6% | -14% | -31% | -33% | - | - |
| skip: market cap $… outside range | 60 | -1% | -3% | +9% | +13% | - | - |
| skip: only … top traders still holding | 36 | -30% | -20% | +26% | -17% | - | - |
| skip: top traders already selling | 35 | -34% | -44% | -20% | -51% | - | - |
| skip: liquidity only $… | 31 | -39% | -45% | -20% | -39% | - | - |
| skip: coin is … min old | 28 | -6% | -10% | -7% | -11% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: top traders only bought $… | 2 | +3% | +3% | - | - | - | - |
| skip: already holding it | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.96 (-8.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
