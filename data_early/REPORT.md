# Paper-trading scoreboard

Updated 2026-12-03 15:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $102.45 (+2.4%) = cash $92.44 + open coins $10.01 (started $100.00)
- Closed trades: 6 | wins 2 | open 2
- Profit: +$5.08 | average win +$10.02 | average loss -$3.74
- Profit without the single best trade: -$6.44
- How trades ended: stop loss 4, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BPAD | 12-03 13:30 | $6.34 | -40% |
| BCAT | 12-03 15:15 | $6.30 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |
| 12-03 14:55 | LMEOW | -$3.02 | stop loss (-45%) |

**Alert scorecard** (361 FOMO alerts logged, 8 bought; 110 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 299 | -22% | -19% | 29% | -22% | -22% |
| 6 hours | 166 | -16% | -27% | 34% | -91% | -16% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 136 | -17% | -18% | 27% |
| 1 hour | Not trending | 163 | -26% | -20% | 30% |
| 1 hour | Graduated | 261 | -12% | -14% | 33% |
| 1 hour | Still bonding | 38 | -90% | -100% | 3% |
| 6 hours | Trending | 85 | -18% | -28% | 38% |
| 6 hours | Not trending | 81 | -15% | -25% | 30% |
| 6 hours | Graduated | 152 | -9% | -22% | 37% |
| 6 hours | Still bonding | 14 | -92% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 112 | -14% | -18% | 29% |
| 1 hour | Not copycat | 187 | -27% | -19% | 29% |
| 6 hours | Copycat | 58 | -18% | -38% | 26% |
| 6 hours | Not copycat | 108 | -15% | -20% | 38% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 110 | -4% | -33% | -11% | -39% | - | - |
| skip: only … top traders still holding | 91 | -32% | -31% | -3% | -23% | - | - |
| skip: top traders already selling | 84 | -36% | -57% | -21% | -43% | - | - |
| skip: market cap $… outside range | 77 | -5% | -3% | +8% | +10% | - | - |
| skip: coin is … min old | 71 | -4% | -10% | -19% | -32% | - | - |
| skip: liquidity only $… | 16 | -80% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 7 | +2% | +1% | -78% | -78% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 1 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
