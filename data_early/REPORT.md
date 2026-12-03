# Paper-trading scoreboard

Updated 2026-12-03 15:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $100.58 (+0.6%) = cash $95.80 + open coins $4.78 (started $100.00)
- Closed trades: 7 | wins 2 | open 1
- Profit: +$2.10 | average win +$10.02 | average loss -$3.59
- Profit without the single best trade: -$9.42
- How trades ended: stop loss 5, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BCAT | 12-03 15:15 | $6.30 | -24% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |
| 12-03 15:20 | BPAD | -$2.98 | stop loss (-46%) |
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |
| 12-03 14:55 | LMEOW | -$3.02 | stop loss (-45%) |

**Alert scorecard** (366 FOMO alerts logged, 8 bought; 112 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 300 | -22% | -19% | 29% | -22% | -22% |
| 6 hours | 167 | -17% | -28% | 34% | -91% | -16% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 136 | -17% | -18% | 27% |
| 1 hour | Not trending | 164 | -26% | -20% | 30% |
| 1 hour | Graduated | 261 | -12% | -14% | 33% |
| 1 hour | Still bonding | 39 | -91% | -100% | 3% |
| 6 hours | Trending | 85 | -18% | -28% | 38% |
| 6 hours | Not trending | 82 | -16% | -28% | 29% |
| 6 hours | Graduated | 152 | -9% | -22% | 37% |
| 6 hours | Still bonding | 15 | -92% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 112 | -14% | -18% | 29% |
| 1 hour | Not copycat | 188 | -27% | -19% | 29% |
| 6 hours | Copycat | 59 | -19% | -38% | 25% |
| 6 hours | Not copycat | 108 | -15% | -20% | 38% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 112 | -4% | -33% | -11% | -39% | - | - |
| skip: only … top traders still holding | 92 | -33% | -33% | -3% | -23% | - | - |
| skip: top traders already selling | 87 | -36% | -57% | -23% | -43% | - | - |
| skip: market cap $… outside range | 78 | -5% | -3% | +8% | +10% | - | - |
| skip: coin is … min old | 71 | -4% | -10% | -19% | -32% | - | - |
| skip: liquidity only $… | 16 | -80% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 7 | +2% | +1% | -78% | -78% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 1 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
