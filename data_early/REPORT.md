# Paper-trading scoreboard

Updated 2026-12-03 14:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $106.14 (+6.1%) = cash $98.74 + open coins $7.40 (started $100.00)
- Closed trades: 6 | wins 2 | open 1
- Profit: +$5.08 | average win +$10.02 | average loss -$3.74
- Profit without the single best trade: -$6.44
- How trades ended: stop loss 4, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BPAD | 12-03 13:30 | $6.34 | +17% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |
| 12-03 14:55 | LMEOW | -$3.02 | stop loss (-45%) |

**Alert scorecard** (351 FOMO alerts logged, 7 bought; 105 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 285 | -21% | -18% | 29% | -22% | -21% |
| 6 hours | 156 | -15% | -25% | 35% | -91% | -14% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 130 | -18% | -19% | 27% |
| 1 hour | Not trending | 155 | -24% | -17% | 31% |
| 1 hour | Graduated | 250 | -12% | -14% | 33% |
| 1 hour | Still bonding | 35 | -90% | -100% | 3% |
| 6 hours | Trending | 79 | -17% | -28% | 39% |
| 6 hours | Not trending | 77 | -12% | -24% | 31% |
| 6 hours | Graduated | 146 | -9% | -22% | 38% |
| 6 hours | Still bonding | 10 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 110 | -14% | -18% | 28% |
| 1 hour | Not copycat | 175 | -26% | -19% | 30% |
| 6 hours | Copycat | 55 | -16% | -37% | 27% |
| 6 hours | Not copycat | 101 | -14% | -20% | 40% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 105 | -3% | -33% | +1% | -37% | - | - |
| skip: only … top traders still holding | 90 | -30% | -31% | -0% | -20% | - | - |
| skip: top traders already selling | 77 | -35% | -57% | -21% | -43% | - | - |
| skip: market cap $… outside range | 76 | -5% | -3% | +9% | +10% | - | - |
| skip: coin is … min old | 71 | -4% | -12% | -19% | -31% | - | - |
| skip: liquidity only $… | 16 | -79% | -100% | -91% | -100% | - | - |
| skip: top traders only bought $… | 7 | +2% | +1% | -78% | -78% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 1 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
