# Paper-trading scoreboard

Updated 2026-11-30 00:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.54 (-20.9%) = cash $36.89 + open coins $2.65 (started $50.00)
- Closed trades: 2 | wins 0 | open 1
- Profit: -$9.01 | average win +$0.00 | average loss -$4.50
- Profit without the single best trade: -$5.00
- How trades ended: stop loss 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Paladin | 11-30 00:45 | $4.10 | -35% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |

**Alert scorecard** (180 FOMO alerts logged, 3 bought; 152 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 156 | +16% | -21% | 26% | -94% | +17% |
| 6 hours | 83 | +20% | -68% | 20% | -97% | +23% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 60 | +12% | -17% | 27% |
| 1 hour | Not trending | 93 | +19% | -34% | 25% |
| 1 hour | Graduated | 126 | +29% | -14% | 29% |
| 1 hour | Still bonding | 29 | -39% | -100% | 10% |
| 6 hours | Trending | 25 | +39% | -43% | 20% |
| 6 hours | Not trending | 55 | +16% | -81% | 22% |
| 6 hours | Graduated | 67 | +27% | -52% | 22% |
| 6 hours | Still bonding | 16 | -10% | -100% | 12% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 68 | +75% | -19% | 25% |
| 1 hour | Not copycat | 88 | -29% | -33% | 27% |
| 6 hours | Copycat | 33 | +108% | -62% | 30% |
| 6 hours | Not copycat | 50 | -38% | -73% | 14% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 152 | -29% | -30% | -48% | -75% | - | - |
| skip: top traders already selling | 60 | -39% | -34% | -72% | -81% | - | - |
| skip: coin is … min old | 43 | -12% | -7% | -29% | -35% | - | - |
| skip: only … top traders still holding | 40 | +170% | -30% | +241% | -50% | - | - |
| skip: liquidity only $… | 19 | -71% | -100% | -78% | -100% | - | - |
| skip: market cap $… outside range | 6 | +31% | +25% | +45% | +45% | - | - |
| skip: top traders only bought $… | 6 | +7% | +5% | -13% | -13% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
