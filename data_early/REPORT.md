# Paper-trading scoreboard

Updated 2026-12-03 13:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $106.64 (+6.6%) = cash $99.35 + open coins $7.29 (started $100.00)
- Closed trades: 3 | wins 1 | open 1
- Profit: +$5.69 | average win +$11.52 | average loss -$2.92
- Profit without the single best trade: -$5.83
- How trades ended: stop loss 2, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BPAD | 12-03 13:30 | $6.34 | +16% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |

**Alert scorecard** (297 FOMO alerts logged, 4 bought; 92 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 235 | -21% | -20% | 29% | -18% | -21% |
| 6 hours | 111 | -6% | -21% | 40% | - | -6% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 115 | -21% | -20% | 25% |
| 1 hour | Not trending | 120 | -21% | -19% | 32% |
| 1 hour | Graduated | 207 | -12% | -15% | 32% |
| 1 hour | Still bonding | 28 | -87% | -100% | 4% |
| 6 hours | Trending | 56 | -12% | -24% | 41% |
| 6 hours | Not trending | 55 | -0% | -19% | 38% |
| 6 hours | Graduated | 104 | -0% | -17% | 42% |
| 6 hours | Still bonding | 7 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 88 | -14% | -22% | 32% |
| 1 hour | Not copycat | 147 | -25% | -19% | 27% |
| 6 hours | Copycat | 37 | -7% | -36% | 35% |
| 6 hours | Not copycat | 74 | -6% | -15% | 42% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 92 | -3% | -38% | -55% | -57% | - | - |
| skip: only … top traders still holding | 75 | -24% | -26% | +18% | -5% | - | - |
| skip: top traders already selling | 66 | -36% | -56% | -17% | -37% | - | - |
| skip: coin is … min old | 64 | -4% | -14% | -8% | -20% | - | - |
| skip: market cap $… outside range | 64 | -4% | -2% | +11% | +16% | - | - |
| skip: liquidity only $… | 15 | -78% | -100% | -89% | -100% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: top traders only bought $… | 4 | +1% | +1% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
