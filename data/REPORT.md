# Paper-trading scoreboard

Updated 2026-12-03 15:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $94.45 (-5.5%) = cash $94.45 + open coins $0.00 (started $100.00)
- Closed trades: 1 | wins 0 | open 0
- Profit: -$5.55 | average win +$0.00 | average loss -$5.55
- Profit without the single best trade: +$0.00
- How trades ended: stop loss 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |

**Alert scorecard** (199 FOMO alerts logged, 1 bought; 81 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 169 | -21% | -14% | 27% | - | -21% |
| 6 hours | 88 | -6% | -20% | 41% | - | -6% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 81 | -18% | -18% | 25% |
| 1 hour | Not trending | 88 | -23% | -12% | 28% |
| 1 hour | Graduated | 151 | -11% | -10% | 30% |
| 1 hour | Still bonding | 18 | -98% | -100% | 0% |
| 6 hours | Trending | 51 | -6% | +0% | 51% |
| 6 hours | Not trending | 37 | -7% | -24% | 27% |
| 6 hours | Graduated | 84 | -2% | -16% | 43% |
| 6 hours | Still bonding | 4 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 43 | -11% | -19% | 16% |
| 1 hour | Not copycat | 126 | -24% | -10% | 30% |
| 6 hours | Copycat | 17 | -4% | -48% | 24% |
| 6 hours | Not copycat | 71 | -7% | -2% | 45% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 81 | -6% | -14% | -32% | -34% | - | - |
| skip: market cap $… outside range | 61 | -1% | -3% | +8% | +12% | - | - |
| skip: top traders already selling | 37 | -36% | -46% | -20% | -51% | - | - |
| skip: only … top traders still holding | 36 | -35% | -22% | +26% | -17% | - | - |
| skip: liquidity only $… | 31 | -41% | -45% | -23% | -42% | - | - |
| skip: coin is … min old | 28 | -6% | -10% | -7% | -11% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: top traders only bought $… | 2 | +3% | +3% | - | - | - | - |
| skip: already holding it | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.97 (-8.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
