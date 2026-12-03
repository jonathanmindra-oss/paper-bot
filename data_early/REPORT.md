# Paper-trading scoreboard

Updated 2026-12-03 09:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $97.33 (-2.7%) = cash $97.33 + open coins $0.00 (started $100.00)
- Closed trades: 1 | wins 0 | open 0
- Profit: -$2.67 | average win +$0.00 | average loss -$2.67
- Profit without the single best trade: +$0.00
- How trades ended: stop loss 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |

**Alert scorecard** (193 FOMO alerts logged, 1 bought; 70 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 156 | -17% | -23% | 31% | -84% | -17% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 79 | -23% | -26% | 24% |
| 1 hour | Not trending | 77 | -12% | -21% | 38% |
| 1 hour | Graduated | 146 | -12% | -20% | 33% |
| 1 hour | Still bonding | 10 | -100% | -100% | 0% |
| 6 hours | Trending | 0 | - | - | - |
| 6 hours | Not trending | 0 | - | - | - |
| 6 hours | Graduated | 0 | - | - | - |
| 6 hours | Still bonding | 0 | - | - | - |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 55 | -5% | -30% | 40% |
| 1 hour | Not copycat | 101 | -24% | -23% | 26% |
| 6 hours | Copycat | 0 | - | - | - |
| 6 hours | Not copycat | 0 | - | - | - |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 70 | +20% | -33% | - | - | - | - |
| skip: top traders already selling | 51 | -31% | -55% | - | - | - | - |
| skip: only … top traders still holding | 50 | -11% | -20% | - | - | - | - |
| skip: coin is … min old | 46 | -4% | -16% | - | - | - | - |
| skip: market cap $… outside range | 30 | -5% | -3% | - | - | - | - |
| skip: liquidity only $… | 11 | -92% | -100% | - | - | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: top traders only bought $… | 1 | -21% | -21% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
