# Paper-trading scoreboard

Updated 2026-11-29 22:30 UTC. Fake money only.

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

**Alert scorecard** (155 FOMO alerts logged, 2 bought; 95 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 114 | +39% | -15% | 32% | -94% | +40% |
| 6 hours | 18 | -59% | -80% | 11% | -100% | -57% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 37 | +43% | -5% | 41% |
| 1 hour | Not trending | 74 | +38% | -29% | 26% |
| 1 hour | Graduated | 92 | +52% | -10% | 35% |
| 1 hour | Still bonding | 21 | -16% | -100% | 14% |
| 6 hours | Trending | 2 | -57% | -57% | 0% |
| 6 hours | Not trending | 13 | -59% | -81% | 15% |
| 6 hours | Graduated | 14 | -47% | -73% | 14% |
| 6 hours | Still bonding | 4 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 52 | +109% | -10% | 33% |
| 1 hour | Not copycat | 62 | -20% | -29% | 31% |
| 6 hours | Copycat | 10 | -67% | -76% | 0% |
| 6 hours | Not copycat | 8 | -49% | -100% | 25% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 95 | -28% | -30% | -39% | -35% | - | - |
| skip: top traders already selling | 51 | -34% | -20% | -69% | -76% | - | - |
| skip: coin is … min old | 37 | -12% | -9% | +14% | +14% | - | - |
| skip: only … top traders still holding | 34 | +290% | -10% | -45% | -45% | - | - |
| skip: liquidity only $… | 17 | -67% | -100% | -100% | -100% | - | - |
| skip: market cap $… outside range | 6 | +31% | +25% | - | - | - | - |
| skip: top traders only bought $… | 6 | -3% | +1% | -13% | -13% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
