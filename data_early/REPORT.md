# Paper-trading scoreboard

Updated 2026-11-30 02:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $45.98 (-8.0%) = cash $45.98 + open coins $0.00 (started $50.00)
- Closed trades: 3 | wins 1 | open 0
- Profit: -$4.02 | average win +$4.99 | average loss -$4.50
- Profit without the single best trade: -$9.01
- How trades ended: stop loss 2, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |

**Alert scorecard** (196 FOMO alerts logged, 3 bought; 196 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 171 | +19% | -19% | 31% | -3% | +20% |
| 6 hours | 116 | +4% | -53% | 21% | -97% | +6% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 63 | +12% | -15% | 29% |
| 1 hour | Not trending | 105 | +24% | -21% | 31% |
| 1 hour | Graduated | 141 | +32% | -10% | 35% |
| 1 hour | Still bonding | 29 | -39% | -100% | 10% |
| 6 hours | Trending | 33 | +20% | -35% | 15% |
| 6 hours | Not trending | 79 | +1% | -74% | 24% |
| 6 hours | Graduated | 93 | +14% | -43% | 24% |
| 6 hours | Still bonding | 22 | -35% | -100% | 9% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 70 | +73% | -19% | 26% |
| 1 hour | Not copycat | 101 | -17% | -15% | 35% |
| 6 hours | Copycat | 53 | +59% | -26% | 30% |
| 6 hours | Not copycat | 63 | -41% | -68% | 13% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 196 | -28% | -27% | -52% | -72% | - | - |
| skip: top traders already selling | 64 | -39% | -34% | -56% | -78% | - | - |
| skip: coin is … min old | 47 | -9% | -5% | -33% | -35% | - | - |
| skip: only … top traders still holding | 46 | +161% | -20% | +202% | -63% | - | - |
| skip: liquidity only $… | 20 | -71% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 7 | +6% | +3% | -18% | -13% | - | - |
| skip: market cap $… outside range | 6 | +31% | +25% | +36% | +8% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
