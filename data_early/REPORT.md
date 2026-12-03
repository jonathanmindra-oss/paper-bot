# Paper-trading scoreboard

Updated 2026-12-03 11:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $97.33 (-2.7%) = cash $97.33 + open coins $0.00 (started $100.00)
- Closed trades: 1 | wins 0 | open 0
- Profit: -$2.67 | average win +$0.00 | average loss -$2.67
- Profit without the single best trade: +$0.00
- How trades ended: stop loss 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |

**Alert scorecard** (231 FOMO alerts logged, 1 bought; 75 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 182 | -19% | -21% | 29% | -84% | -18% |
| 6 hours | 15 | +33% | +8% | 60% | - | +33% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 90 | -22% | -22% | 24% |
| 1 hour | Not trending | 92 | -16% | -16% | 34% |
| 1 hour | Graduated | 165 | -11% | -19% | 32% |
| 1 hour | Still bonding | 17 | -90% | -100% | 0% |
| 6 hours | Trending | 10 | +41% | +7% | 60% |
| 6 hours | Not trending | 5 | +18% | +42% | 60% |
| 6 hours | Graduated | 15 | +33% | +8% | 60% |
| 6 hours | Still bonding | 0 | - | - | - |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 64 | -11% | -31% | 36% |
| 1 hour | Not copycat | 118 | -23% | -20% | 25% |
| 6 hours | Copycat | 5 | -21% | -6% | 40% |
| 6 hours | Not copycat | 10 | +61% | +50% | 70% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 75 | +3% | -34% | -37% | -34% | - | - |
| skip: only … top traders still holding | 59 | -13% | -21% | +114% | +60% | - | - |
| skip: coin is … min old | 56 | -5% | -16% | -2% | -6% | - | - |
| skip: top traders already selling | 56 | -31% | -55% | -17% | +5% | - | - |
| skip: market cap $… outside range | 42 | -2% | -1% | - | - | - | - |
| skip: liquidity only $… | 11 | -89% | -100% | - | - | - | - |
| skip: no DEX Screener price yet | 4 | - | - | - | - | - | - |
| skip: top traders only bought $… | 2 | -21% | -21% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
