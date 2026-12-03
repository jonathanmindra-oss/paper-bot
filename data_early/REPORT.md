# Paper-trading scoreboard

Updated 2026-12-03 13:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $105.69 (+5.7%) = cash $105.69 + open coins $0.00 (started $100.00)
- Closed trades: 3 | wins 1 | open 0
- Profit: +$5.69 | average win +$11.52 | average loss -$2.92
- Profit without the single best trade: -$5.83
- How trades ended: stop loss 2, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |

**Alert scorecard** (277 FOMO alerts logged, 3 bought; 89 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 221 | -20% | -20% | 29% | -18% | -20% |
| 6 hours | 94 | -4% | -20% | 40% | - | -4% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 109 | -22% | -22% | 24% |
| 1 hour | Not trending | 112 | -18% | -15% | 34% |
| 1 hour | Graduated | 197 | -11% | -15% | 32% |
| 1 hour | Still bonding | 24 | -93% | -100% | 0% |
| 6 hours | Trending | 47 | -11% | -22% | 40% |
| 6 hours | Not trending | 47 | +4% | -16% | 40% |
| 6 hours | Graduated | 87 | +4% | -13% | 44% |
| 6 hours | Still bonding | 7 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 81 | -14% | -30% | 32% |
| 1 hour | Not copycat | 140 | -23% | -18% | 27% |
| 6 hours | Copycat | 29 | -8% | -37% | 34% |
| 6 hours | Not copycat | 65 | -2% | -13% | 43% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 89 | -2% | -38% | -51% | -51% | - | - |
| skip: only … top traders still holding | 69 | -22% | -26% | +31% | -5% | - | - |
| skip: top traders already selling | 66 | -36% | -57% | -15% | -33% | - | - |
| skip: coin is … min old | 61 | -5% | -14% | -6% | -13% | - | - |
| skip: market cap $… outside range | 56 | -3% | -2% | +10% | +18% | - | - |
| skip: liquidity only $… | 14 | -89% | -100% | -89% | -100% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: top traders only bought $… | 3 | +1% | +1% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
