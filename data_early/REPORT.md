# Paper-trading scoreboard

Updated 2026-12-03 16:10 UTC. Fake money only.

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

**Alert scorecard** (389 FOMO alerts logged, 8 bought; 118 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 331 | -22% | -19% | 28% | -36% | -22% |
| 6 hours | 178 | -17% | -25% | 34% | -91% | -17% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 148 | -17% | -18% | 27% |
| 1 hour | Not trending | 183 | -26% | -20% | 29% |
| 1 hour | Graduated | 288 | -12% | -14% | 32% |
| 1 hour | Still bonding | 43 | -91% | -100% | 2% |
| 6 hours | Trending | 89 | -18% | -25% | 36% |
| 6 hours | Not trending | 89 | -16% | -25% | 31% |
| 6 hours | Graduated | 162 | -10% | -21% | 37% |
| 6 hours | Still bonding | 16 | -92% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 127 | -13% | -17% | 28% |
| 1 hour | Not copycat | 204 | -28% | -20% | 28% |
| 6 hours | Copycat | 63 | -21% | -39% | 25% |
| 6 hours | Not copycat | 115 | -15% | -17% | 38% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 118 | +3% | -29% | -18% | -44% | - | - |
| skip: only … top traders still holding | 98 | -36% | -40% | -6% | -24% | - | - |
| skip: top traders already selling | 93 | -38% | -57% | -22% | -43% | - | - |
| skip: coin is … min old | 79 | -3% | -10% | -19% | -32% | - | - |
| skip: market cap $… outside range | 79 | -4% | -2% | +6% | +8% | - | - |
| skip: liquidity only $… | 17 | -80% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 8 | -1% | -2% | -78% | -78% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
