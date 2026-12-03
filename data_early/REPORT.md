# Paper-trading scoreboard

Updated 2026-12-03 14:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $108.03 (+8.0%) = cash $95.27 + open coins $12.76 (started $100.00)
- Closed trades: 5 | wins 2 | open 2
- Profit: +$8.10 | average win +$10.02 | average loss -$3.98
- Profit without the single best trade: -$3.42
- How trades ended: stop loss 3, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BPAD | 12-03 13:30 | $6.34 | +26% |
| LMEOW | 12-03 14:40 | $6.49 | -25% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |

**Alert scorecard** (346 FOMO alerts logged, 7 bought; 103 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 281 | -21% | -19% | 29% | -22% | -21% |
| 6 hours | 156 | -15% | -25% | 35% | -91% | -14% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 128 | -18% | -19% | 27% |
| 1 hour | Not trending | 153 | -24% | -17% | 31% |
| 1 hour | Graduated | 246 | -12% | -14% | 33% |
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
| 1 hour | Copycat | 109 | -14% | -18% | 28% |
| 1 hour | Not copycat | 172 | -26% | -19% | 30% |
| 6 hours | Copycat | 55 | -16% | -37% | 27% |
| 6 hours | Not copycat | 101 | -14% | -20% | 40% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 103 | -2% | -33% | +1% | -37% | - | - |
| skip: only … top traders still holding | 88 | -31% | -31% | -0% | -20% | - | - |
| skip: market cap $… outside range | 76 | -5% | -3% | +9% | +10% | - | - |
| skip: top traders already selling | 75 | -34% | -56% | -21% | -43% | - | - |
| skip: coin is … min old | 70 | -4% | -12% | -19% | -31% | - | - |
| skip: liquidity only $… | 16 | -79% | -100% | -91% | -100% | - | - |
| skip: top traders only bought $… | 7 | +2% | +1% | -78% | -78% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 1 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
