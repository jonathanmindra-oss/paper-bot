# Paper-trading scoreboard

Updated 2026-12-03 20:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $94.45 (-5.5%) = cash $94.45 + open coins $0.00 (started $100.00)
- Closed trades: 1 | wins 0 | open 0
- Profit: -$5.55 | average win +$0.00 | average loss -$5.55
- Profit without the single best trade: +$0.00
- How trades ended: stop loss 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |

**Alert scorecard** (307 FOMO alerts logged, 1 bought; 113 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 273 | -19% | -14% | 31% | -39% | -19% |
| 6 hours | 168 | -15% | -11% | 40% | - | -15% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 129 | -17% | -18% | 27% |
| 1 hour | Not trending | 144 | -20% | -11% | 35% |
| 1 hour | Graduated | 240 | -11% | -11% | 33% |
| 1 hour | Still bonding | 33 | -76% | -100% | 18% |
| 6 hours | Trending | 81 | -8% | -6% | 43% |
| 6 hours | Not trending | 87 | -22% | -20% | 37% |
| 6 hours | Graduated | 150 | -5% | -4% | 45% |
| 6 hours | Still bonding | 18 | -99% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 87 | -10% | -14% | 30% |
| 1 hour | Not copycat | 186 | -23% | -11% | 32% |
| 6 hours | Copycat | 43 | -9% | -21% | 33% |
| 6 hours | Not copycat | 125 | -17% | -6% | 42% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 113 | -10% | -19% | -31% | -33% | - | - |
| skip: market cap $… outside range | 77 | -0% | -1% | +7% | +6% | - | - |
| skip: coin is … min old | 63 | -8% | -10% | -9% | -18% | - | - |
| skip: only … top traders still holding | 59 | -41% | -37% | -30% | -48% | - | - |
| skip: top traders already selling | 59 | -30% | -29% | -29% | -45% | - | - |
| skip: liquidity only $… | 42 | -23% | -45% | -34% | -48% | - | - |
| skip: top traders only bought $… | 3 | +5% | +6% | +11% | +11% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.60 (-8.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
