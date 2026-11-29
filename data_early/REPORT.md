# Paper-trading scoreboard

Updated 2026-11-29 19:30 UTC. Fake money only.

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

**Alert scorecard** (103 FOMO alerts logged, 2 bought; 57 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 59 | +85% | -20% | 32% | -94% | +88% |
| 6 hours | 18 | -59% | -80% | 11% | -100% | -57% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 3 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 20 | +63% | -4% | 45% |
| 1 hour | Not trending | 37 | +101% | -59% | 24% |
| 1 hour | Graduated | 48 | +93% | -14% | 33% |
| 1 hour | Still bonding | 11 | +52% | -100% | 27% |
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
| 1 hour | Copycat | 19 | +293% | -8% | 42% |
| 1 hour | Not copycat | 40 | -13% | -32% | 28% |
| 6 hours | Copycat | 10 | -67% | -76% | 0% |
| 6 hours | Not copycat | 8 | -49% | -100% | 25% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 57 | -32% | -36% | -39% | -35% | - | - |
| skip: top traders already selling | 37 | -46% | -42% | -69% | -76% | - | - |
| skip: only … top traders still holding | 24 | +509% | -13% | -45% | -45% | - | - |
| skip: coin is … min old | 18 | -12% | -1% | +14% | +14% | - | - |
| skip: liquidity only $… | 15 | -50% | -53% | -100% | -100% | - | - |
| skip: market cap $… outside range | 5 | +66% | +66% | - | - | - | - |
| skip: top traders only bought $… | 2 | - | - | -13% | -13% | - | - |

## Coinbase trend rules

- Not started yet.
