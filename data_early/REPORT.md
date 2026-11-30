# Paper-trading scoreboard

Updated 2026-11-30 01:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $44.22 (-11.6%) = cash $36.89 + open coins $7.33 (started $50.00)
- Closed trades: 2 | wins 0 | open 1
- Profit: -$9.01 | average win +$0.00 | average loss -$4.50
- Profit without the single best trade: -$5.00
- How trades ended: stop loss 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Paladin | 11-30 00:45 | $4.10 | +80% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |

**Alert scorecard** (189 FOMO alerts logged, 3 bought; 160 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 159 | +16% | -20% | 27% | -94% | +17% |
| 6 hours | 96 | +10% | -71% | 19% | -97% | +13% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 60 | +12% | -17% | 27% |
| 1 hour | Not trending | 96 | +19% | -33% | 26% |
| 1 hour | Graduated | 129 | +28% | -14% | 30% |
| 1 hour | Still bonding | 29 | -39% | -100% | 10% |
| 6 hours | Trending | 28 | +31% | -35% | 18% |
| 6 hours | Not trending | 65 | +5% | -81% | 20% |
| 6 hours | Graduated | 75 | +22% | -51% | 21% |
| 6 hours | Still bonding | 21 | -32% | -100% | 10% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 69 | +74% | -19% | 25% |
| 1 hour | Not copycat | 90 | -28% | -31% | 29% |
| 6 hours | Copycat | 39 | +86% | -61% | 26% |
| 6 hours | Not copycat | 57 | -41% | -82% | 14% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 160 | -30% | -30% | -49% | -60% | - | - |
| skip: top traders already selling | 60 | -39% | -34% | -69% | -81% | - | - |
| skip: coin is … min old | 46 | -11% | -6% | -26% | -26% | - | - |
| skip: only … top traders still holding | 44 | +165% | -34% | +225% | -63% | - | - |
| skip: liquidity only $… | 20 | -71% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 7 | +7% | +5% | -16% | -16% | - | - |
| skip: market cap $… outside range | 6 | +31% | +25% | +36% | +8% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
