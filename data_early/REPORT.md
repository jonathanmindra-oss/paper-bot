# Paper-trading scoreboard

Updated 2026-12-03 17:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $95.61 (-4.4%) = cash $95.61 + open coins $0.00 (started $100.00)
- Closed trades: 9 | wins 2 | open 0
- Profit: -$4.39 | average win +$10.02 | average loss -$3.49
- Profit without the single best trade: -$15.91
- How trades ended: stop loss 7, take profit 2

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
| 12-03 17:30 | BITCOPE | -$2.77 | stop loss (-46%) |

**Alert scorecard** (466 FOMO alerts logged, 9 bought; 130 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 374 | -23% | -20% | 29% | -38% | -22% |
| 6 hours | 209 | -18% | -23% | 36% | -91% | -18% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 170 | -17% | -18% | 29% |
| 1 hour | Not trending | 204 | -28% | -23% | 28% |
| 1 hour | Graduated | 326 | -12% | -14% | 33% |
| 1 hour | Still bonding | 48 | -92% | -100% | 2% |
| 6 hours | Trending | 104 | -18% | -22% | 38% |
| 6 hours | Not trending | 105 | -18% | -24% | 34% |
| 6 hours | Graduated | 188 | -11% | -20% | 39% |
| 6 hours | Still bonding | 21 | -88% | -100% | 5% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 149 | -13% | -17% | 30% |
| 1 hour | Not copycat | 225 | -29% | -23% | 28% |
| 6 hours | Copycat | 73 | -23% | -39% | 26% |
| 6 hours | Not copycat | 136 | -16% | -16% | 41% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 137 | -39% | -46% | -11% | -25% | - | - |
| skip: under … FOMO traders | 130 | +1% | -28% | -20% | -45% | - | - |
| skip: top traders already selling | 107 | -35% | -52% | -28% | -44% | - | - |
| skip: coin is … min old | 97 | -3% | -10% | -18% | -27% | - | - |
| skip: market cap $… outside range | 80 | -5% | -3% | +5% | +8% | - | - |
| skip: liquidity only $… | 20 | -82% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 9 | +0% | -1% | -30% | -30% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
