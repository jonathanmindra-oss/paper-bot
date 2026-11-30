# Paper-trading scoreboard

Updated 2026-11-30 00:35 UTC. Fake money only.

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

**Alert scorecard** (176 FOMO alerts logged, 2 bought; 142 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 153 | +17% | -21% | 26% | -94% | +18% |
| 6 hours | 73 | +25% | -74% | 19% | -97% | +28% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 60 | +12% | -17% | 27% |
| 1 hour | Not trending | 90 | +21% | -34% | 24% |
| 1 hour | Graduated | 123 | +30% | -14% | 29% |
| 1 hour | Still bonding | 29 | -39% | -100% | 10% |
| 6 hours | Trending | 19 | +47% | -47% | 16% |
| 6 hours | Not trending | 51 | +22% | -80% | 22% |
| 6 hours | Graduated | 57 | +35% | -59% | 21% |
| 6 hours | Still bonding | 16 | -10% | -100% | 12% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 68 | +75% | -19% | 25% |
| 1 hour | Not copycat | 85 | -30% | -34% | 27% |
| 6 hours | Copycat | 25 | +146% | -74% | 28% |
| 6 hours | Not copycat | 48 | -38% | -73% | 15% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 142 | -28% | -29% | -49% | -75% | - | - |
| skip: top traders already selling | 60 | -39% | -34% | -74% | -81% | - | - |
| skip: coin is … min old | 42 | -13% | -9% | -29% | -38% | - | - |
| skip: only … top traders still holding | 39 | +177% | -27% | +276% | -63% | - | - |
| skip: liquidity only $… | 19 | -71% | -100% | -78% | -100% | - | - |
| skip: market cap $… outside range | 6 | +31% | +25% | +86% | +86% | - | - |
| skip: top traders only bought $… | 6 | +7% | +5% | -13% | -13% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
