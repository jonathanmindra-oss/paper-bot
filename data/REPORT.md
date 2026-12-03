# Paper-trading scoreboard

Updated 2026-12-03 21:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $101.00 (+1.0%) = cash $85.00 + open coins $16.00 (started $100.00)
- Closed trades: 1 | wins 0 | open 1
- Profit: -$5.55 | average win +$0.00 | average loss -$5.55
- Profit without the single best trade: +$0.00
- How trades ended: stop loss 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| OPCAT | 12-03 21:25 | $9.45 | +70% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |

**Alert scorecard** (335 FOMO alerts logged, 2 bought; 123 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 299 | -20% | -14% | 31% | -39% | -20% |
| 6 hours | 201 | -19% | -16% | 38% | -88% | -19% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 141 | -20% | -18% | 26% |
| 1 hour | Not trending | 158 | -20% | -10% | 35% |
| 1 hour | Graduated | 263 | -12% | -11% | 32% |
| 1 hour | Still bonding | 36 | -72% | -100% | 19% |
| 6 hours | Trending | 94 | -15% | -9% | 38% |
| 6 hours | Not trending | 107 | -22% | -20% | 37% |
| 6 hours | Graduated | 180 | -10% | -6% | 42% |
| 6 hours | Still bonding | 21 | -99% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 98 | -9% | -14% | 31% |
| 1 hour | Not copycat | 201 | -25% | -15% | 31% |
| 6 hours | Copycat | 54 | -13% | -21% | 33% |
| 6 hours | Not copycat | 147 | -21% | -8% | 39% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 123 | -10% | -19% | -26% | -31% | - | - |
| skip: market cap $… outside range | 79 | -0% | -1% | +7% | +5% | - | - |
| skip: top traders already selling | 70 | -31% | -30% | -39% | -68% | - | - |
| skip: coin is … min old | 66 | -6% | -6% | -11% | -18% | - | - |
| skip: only … top traders still holding | 64 | -43% | -49% | -27% | -48% | - | - |
| skip: liquidity only $… | 46 | -30% | -52% | -40% | -49% | - | - |
| skip: top traders only bought $… | 5 | +5% | +6% | +11% | +11% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $47.85 (-4.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
