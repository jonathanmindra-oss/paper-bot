# Paper-trading scoreboard

Updated 2026-12-03 14:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $112.57 (+12.6%) = cash $95.27 + open coins $17.30 (started $100.00)
- Closed trades: 5 | wins 2 | open 2
- Profit: +$8.10 | average win +$10.02 | average loss -$3.98
- Profit without the single best trade: -$3.42
- How trades ended: stop loss 3, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BPAD | 12-03 13:30 | $6.34 | +73% |
| LMEOW | 12-03 14:40 | $6.49 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |

**Alert scorecard** (337 FOMO alerts logged, 7 bought; 100 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 276 | -21% | -18% | 29% | -3% | -21% |
| 6 hours | 149 | -13% | -24% | 36% | -91% | -13% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 128 | -18% | -19% | 27% |
| 1 hour | Not trending | 148 | -23% | -16% | 32% |
| 1 hour | Graduated | 241 | -11% | -14% | 33% |
| 1 hour | Still bonding | 35 | -90% | -100% | 3% |
| 6 hours | Trending | 76 | -17% | -31% | 38% |
| 6 hours | Not trending | 73 | -9% | -23% | 33% |
| 6 hours | Graduated | 141 | -8% | -22% | 38% |
| 6 hours | Still bonding | 8 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 108 | -14% | -18% | 29% |
| 1 hour | Not copycat | 168 | -25% | -18% | 30% |
| 6 hours | Copycat | 53 | -16% | -37% | 28% |
| 6 hours | Not copycat | 96 | -12% | -19% | 40% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 100 | -1% | -32% | +3% | -36% | - | - |
| skip: only … top traders still holding | 87 | -30% | -31% | +5% | -17% | - | - |
| skip: market cap $… outside range | 75 | -5% | -3% | +9% | +12% | - | - |
| skip: top traders already selling | 72 | -33% | -56% | -20% | -43% | - | - |
| skip: coin is … min old | 68 | -4% | -12% | -18% | -31% | - | - |
| skip: liquidity only $… | 16 | -79% | -100% | -91% | -100% | - | - |
| skip: top traders only bought $… | 6 | -0% | -1% | -78% | -78% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
