# Paper-trading scoreboard

Updated 2026-12-03 07:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.00 (+0.0%) = cash $100.00 + open coins $0.00 (started $100.00)
- Closed trades: 0 | wins 0 | open 0

**Alert scorecard** (104 FOMO alerts logged, 0 bought; 16 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 53 | -26% | -34% | 19% | - | -26% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 31 | -34% | -37% | 6% |
| 1 hour | Not trending | 22 | -16% | -22% | 36% |
| 1 hour | Graduated | 51 | -23% | -30% | 20% |
| 1 hour | Still bonding | 2 | -100% | -100% | 0% |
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
| 1 hour | Copycat | 12 | -48% | -49% | 8% |
| 1 hour | Not copycat | 41 | -20% | -23% | 22% |
| 6 hours | Copycat | 0 | - | - | - |
| 6 hours | Not copycat | 0 | - | - | - |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: top traders already selling | 40 | -41% | -52% | - | - | - | - |
| skip: coin is … min old | 25 | -27% | -29% | - | - | - | - |
| skip: only … top traders still holding | 23 | +6% | -5% | - | - | - | - |
| skip: under … FOMO traders | 16 | -48% | -57% | - | - | - | - |
| skip: market cap $… outside range | 10 | -44% | -42% | - | - | - | - |
| skip: liquidity only $… | 5 | -100% | -100% | - | - | - | - |
| skip: no DEX Screener price yet | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
