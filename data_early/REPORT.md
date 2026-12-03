# Paper-trading scoreboard

Updated 2026-12-03 17:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $96.17 (-3.8%) = cash $92.48 + open coins $3.69 (started $100.00)
- Closed trades: 8 | wins 2 | open 1
- Profit: -$1.62 | average win +$10.02 | average loss -$3.61
- Profit without the single best trade: -$13.14
- How trades ended: stop loss 6, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BITCOPE | 12-03 17:20 | $5.90 | -37% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |
| 12-03 15:20 | BPAD | -$2.98 | stop loss (-46%) |
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |
| 12-03 14:55 | LMEOW | -$3.02 | stop loss (-45%) |
| 12-03 15:55 | BCAT | -$3.72 | stop loss (-58%) |

**Alert scorecard** (462 FOMO alerts logged, 9 bought; 129 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 370 | -23% | -20% | 29% | -38% | -22% |
| 6 hours | 206 | -17% | -23% | 36% | -91% | -17% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 170 | -17% | -18% | 29% |
| 1 hour | Not trending | 200 | -28% | -22% | 28% |
| 1 hour | Graduated | 323 | -13% | -14% | 33% |
| 1 hour | Still bonding | 47 | -92% | -100% | 2% |
| 6 hours | Trending | 103 | -18% | -22% | 38% |
| 6 hours | Not trending | 103 | -17% | -24% | 35% |
| 6 hours | Graduated | 186 | -10% | -19% | 40% |
| 6 hours | Still bonding | 20 | -87% | -100% | 5% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 147 | -14% | -17% | 30% |
| 1 hour | Not copycat | 223 | -28% | -23% | 28% |
| 6 hours | Copycat | 71 | -22% | -38% | 27% |
| 6 hours | Not copycat | 135 | -15% | -16% | 41% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 135 | -39% | -46% | -9% | -24% | - | - |
| skip: under … FOMO traders | 129 | +1% | -28% | -20% | -45% | - | - |
| skip: top traders already selling | 106 | -35% | -51% | -27% | -44% | - | - |
| skip: coin is … min old | 96 | -5% | -10% | -17% | -23% | - | - |
| skip: market cap $… outside range | 80 | -5% | -3% | +5% | +8% | - | - |
| skip: liquidity only $… | 20 | -82% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 9 | +0% | -1% | -30% | -30% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
