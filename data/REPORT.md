# Paper-trading scoreboard

Updated 2026-12-03 18:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $94.45 (-5.5%) = cash $94.45 + open coins $0.00 (started $100.00)
- Closed trades: 1 | wins 0 | open 0
- Profit: -$5.55 | average win +$0.00 | average loss -$5.55
- Profit without the single best trade: +$0.00
- How trades ended: stop loss 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |

**Alert scorecard** (262 FOMO alerts logged, 1 bought; 102 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 233 | -19% | -14% | 29% | -39% | -19% |
| 6 hours | 122 | -8% | -11% | 43% | - | -8% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 114 | -17% | -17% | 29% |
| 1 hour | Not trending | 119 | -21% | -14% | 29% |
| 1 hour | Graduated | 210 | -11% | -11% | 32% |
| 1 hour | Still bonding | 23 | -94% | -100% | 0% |
| 6 hours | Trending | 66 | -6% | -1% | 48% |
| 6 hours | Not trending | 56 | -12% | -20% | 38% |
| 6 hours | Graduated | 115 | -3% | -6% | 46% |
| 6 hours | Still bonding | 7 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 67 | -7% | -16% | 25% |
| 1 hour | Not copycat | 166 | -24% | -11% | 31% |
| 6 hours | Copycat | 25 | -17% | -46% | 20% |
| 6 hours | Not copycat | 97 | -6% | -1% | 49% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 102 | -6% | -14% | -32% | -34% | - | - |
| skip: market cap $… outside range | 65 | -1% | -2% | +4% | +8% | - | - |
| skip: only … top traders still holding | 53 | -38% | -34% | -2% | -24% | - | - |
| skip: top traders already selling | 52 | -37% | -42% | -24% | -45% | - | - |
| skip: coin is … min old | 49 | -4% | -6% | -1% | -1% | - | - |
| skip: liquidity only $… | 36 | -26% | -47% | -23% | -42% | - | - |
| skip: top traders only bought $… | 3 | +5% | +6% | +19% | +19% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $46.61 (-6.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
