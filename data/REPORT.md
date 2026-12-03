# Paper-trading scoreboard

Updated 2026-12-03 21:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $94.45 (-5.5%) = cash $94.45 + open coins $0.00 (started $100.00)
- Closed trades: 1 | wins 0 | open 0
- Profit: -$5.55 | average win +$0.00 | average loss -$5.55
- Profit without the single best trade: +$0.00
- How trades ended: stop loss 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |

**Alert scorecard** (324 FOMO alerts logged, 1 bought; 117 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 295 | -19% | -14% | 31% | -39% | -19% |
| 6 hours | 194 | -20% | -15% | 38% | -88% | -19% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 139 | -18% | -18% | 27% |
| 1 hour | Not trending | 156 | -19% | -10% | 35% |
| 1 hour | Graduated | 260 | -12% | -11% | 32% |
| 1 hour | Still bonding | 35 | -72% | -100% | 20% |
| 6 hours | Trending | 91 | -14% | -8% | 40% |
| 6 hours | Not trending | 103 | -25% | -20% | 37% |
| 6 hours | Graduated | 173 | -10% | -5% | 43% |
| 6 hours | Still bonding | 21 | -99% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 97 | -9% | -14% | 30% |
| 1 hour | Not copycat | 198 | -24% | -15% | 31% |
| 6 hours | Copycat | 52 | -11% | -20% | 35% |
| 6 hours | Not copycat | 142 | -23% | -9% | 39% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 117 | -10% | -19% | -26% | -31% | - | - |
| skip: market cap $… outside range | 79 | -0% | -1% | +7% | +5% | - | - |
| skip: coin is … min old | 65 | -6% | -6% | -9% | -13% | - | - |
| skip: top traders already selling | 64 | -30% | -30% | -42% | -67% | - | - |
| skip: only … top traders still holding | 63 | -43% | -49% | -33% | -57% | - | - |
| skip: liquidity only $… | 44 | -27% | -47% | -38% | -49% | - | - |
| skip: top traders only bought $… | 5 | +5% | +6% | +11% | +11% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $46.55 (-6.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
