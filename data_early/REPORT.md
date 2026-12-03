# Paper-trading scoreboard

Updated 2026-12-03 15:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $102.20 (+2.2%) = cash $95.80 + open coins $6.40 (started $100.00)
- Closed trades: 7 | wins 2 | open 1
- Profit: +$2.10 | average win +$10.02 | average loss -$3.59
- Profit without the single best trade: -$9.42
- How trades ended: stop loss 5, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BCAT | 12-03 15:15 | $6.30 | +2% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |
| 12-03 15:20 | BPAD | -$2.98 | stop loss (-46%) |
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |
| 12-03 14:55 | LMEOW | -$3.02 | stop loss (-45%) |

**Alert scorecard** (373 FOMO alerts logged, 8 bought; 113 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 310 | -21% | -18% | 28% | -34% | -21% |
| 6 hours | 175 | -17% | -25% | 34% | -91% | -17% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 138 | -17% | -18% | 28% |
| 1 hour | Not trending | 172 | -25% | -19% | 29% |
| 1 hour | Graduated | 269 | -11% | -13% | 32% |
| 1 hour | Still bonding | 41 | -91% | -100% | 2% |
| 6 hours | Trending | 89 | -18% | -25% | 36% |
| 6 hours | Not trending | 86 | -16% | -25% | 31% |
| 6 hours | Graduated | 160 | -10% | -21% | 37% |
| 6 hours | Still bonding | 15 | -92% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 117 | -14% | -18% | 27% |
| 1 hour | Not copycat | 193 | -26% | -19% | 29% |
| 6 hours | Copycat | 62 | -21% | -39% | 26% |
| 6 hours | Not copycat | 113 | -15% | -17% | 38% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 113 | -4% | -33% | -16% | -44% | - | - |
| skip: only … top traders still holding | 92 | -34% | -35% | -6% | -24% | - | - |
| skip: top traders already selling | 89 | -37% | -58% | -22% | -43% | - | - |
| skip: market cap $… outside range | 79 | -5% | -3% | +6% | +8% | - | - |
| skip: coin is … min old | 75 | -5% | -12% | -19% | -32% | - | - |
| skip: liquidity only $… | 16 | -80% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 7 | +1% | -1% | -78% | -78% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 1 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
