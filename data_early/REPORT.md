# Paper-trading scoreboard

Updated 2026-11-30 04:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $46.92 (-6.2%) = cash $36.78 + open coins $10.14 (started $50.00)
- Closed trades: 3 | wins 1 | open 2
- Profit: -$4.02 | average win +$4.99 | average loss -$4.50
- Profit without the single best trade: -$9.01
- How trades ended: stop loss 2, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Peepleware | 11-30 03:00 | $4.60 | +23% |
| Calloor | 11-30 04:10 | $4.60 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |

**Alert scorecard** (227 FOMO alerts logged, 5 bought; 232 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 188 | +15% | -19% | 30% | +17% | +15% |
| 6 hours | 140 | -4% | -56% | 21% | -97% | -3% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 66 | +13% | -14% | 30% |
| 1 hour | Not trending | 119 | +15% | -27% | 29% |
| 1 hour | Graduated | 154 | +28% | -11% | 34% |
| 1 hour | Still bonding | 33 | -46% | -100% | 9% |
| 6 hours | Trending | 44 | +3% | -39% | 16% |
| 6 hours | Not trending | 92 | -6% | -75% | 25% |
| 6 hours | Graduated | 111 | +7% | -41% | 25% |
| 6 hours | Still bonding | 28 | -49% | -100% | 7% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 70 | +73% | -19% | 26% |
| 1 hour | Not copycat | 118 | -20% | -22% | 32% |
| 6 hours | Copycat | 61 | +42% | -40% | 26% |
| 6 hours | Not copycat | 79 | -40% | -66% | 18% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 232 | -31% | -38% | -52% | -70% | - | - |
| skip: top traders already selling | 71 | -41% | -34% | -58% | -80% | - | - |
| skip: only … top traders still holding | 59 | +141% | -27% | +138% | -81% | - | - |
| skip: coin is … min old | 51 | -9% | -5% | -26% | -29% | - | - |
| skip: liquidity only $… | 22 | -72% | -100% | -86% | -100% | - | - |
| skip: top traders only bought $… | 8 | +5% | +1% | -5% | -12% | - | - |
| skip: market cap $… outside range | 7 | +19% | +2% | +33% | +14% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: already holding it | 1 | +47% | +47% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
