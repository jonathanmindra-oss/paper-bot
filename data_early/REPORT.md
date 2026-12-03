# Paper-trading scoreboard

Updated 2026-12-03 17:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $98.38 (-1.6%) = cash $98.38 + open coins $0.00 (started $100.00)
- Closed trades: 8 | wins 2 | open 0
- Profit: -$1.62 | average win +$10.02 | average loss -$3.61
- Profit without the single best trade: -$13.14
- How trades ended: stop loss 6, take profit 2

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

**Alert scorecard** (447 FOMO alerts logged, 8 bought; 127 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 357 | -22% | -19% | 29% | -38% | -21% |
| 6 hours | 199 | -17% | -22% | 37% | -91% | -16% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 165 | -16% | -18% | 28% |
| 1 hour | Not trending | 192 | -26% | -21% | 29% |
| 1 hour | Graduated | 313 | -12% | -14% | 33% |
| 1 hour | Still bonding | 44 | -91% | -100% | 2% |
| 6 hours | Trending | 99 | -16% | -22% | 39% |
| 6 hours | Not trending | 100 | -17% | -24% | 34% |
| 6 hours | Graduated | 179 | -9% | -19% | 40% |
| 6 hours | Still bonding | 20 | -87% | -100% | 5% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 142 | -12% | -15% | 31% |
| 1 hour | Not copycat | 215 | -28% | -22% | 27% |
| 6 hours | Copycat | 66 | -20% | -38% | 29% |
| 6 hours | Not copycat | 133 | -15% | -16% | 41% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 130 | -36% | -41% | -8% | -24% | - | - |
| skip: under … FOMO traders | 127 | +2% | -28% | -20% | -45% | - | - |
| skip: top traders already selling | 102 | -34% | -51% | -26% | -44% | - | - |
| skip: coin is … min old | 93 | -5% | -10% | -16% | -23% | - | - |
| skip: market cap $… outside range | 80 | -4% | -2% | +5% | +8% | - | - |
| skip: liquidity only $… | 18 | -80% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 9 | -1% | -2% | -30% | -30% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
