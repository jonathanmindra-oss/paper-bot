# Paper-trading scoreboard

Updated 2026-11-30 00:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $40.99 (-18.0%) = cash $40.99 + open coins $0.00 (started $50.00)
- Closed trades: 2 | wins 0 | open 0
- Profit: -$9.01 | average win +$0.00 | average loss -$4.50
- Profit without the single best trade: -$5.00
- How trades ended: stop loss 2

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |

**Alert scorecard** (175 FOMO alerts logged, 2 bought; 133 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 149 | +19% | -20% | 26% | -94% | +20% |
| 6 hours | 58 | -41% | -80% | 14% | -97% | -39% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 60 | +12% | -17% | 27% |
| 1 hour | Not trending | 86 | +25% | -33% | 24% |
| 1 hour | Graduated | 121 | +31% | -14% | 29% |
| 1 hour | Still bonding | 27 | -34% | -100% | 11% |
| 6 hours | Trending | 14 | -12% | -49% | 7% |
| 6 hours | Not trending | 41 | -50% | -84% | 17% |
| 6 hours | Graduated | 45 | -54% | -73% | 13% |
| 6 hours | Still bonding | 13 | +2% | -100% | 15% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 67 | +77% | -19% | 25% |
| 1 hour | Not copycat | 82 | -28% | -33% | 27% |
| 6 hours | Copycat | 15 | -51% | -77% | 13% |
| 6 hours | Not copycat | 43 | -38% | -84% | 14% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 133 | -26% | -27% | -53% | -76% | - | - |
| skip: top traders already selling | 60 | -38% | -33% | -73% | -84% | - | - |
| skip: coin is … min old | 41 | -13% | -9% | -32% | -43% | - | - |
| skip: only … top traders still holding | 39 | +182% | -30% | +52% | -81% | - | - |
| skip: liquidity only $… | 19 | -67% | -100% | -80% | -100% | - | - |
| skip: market cap $… outside range | 6 | +31% | +25% | +82% | +82% | - | - |
| skip: top traders only bought $… | 6 | +7% | +5% | -13% | -13% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
