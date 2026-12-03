# Paper-trading scoreboard

Updated 2026-12-03 19:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $95.52 (-4.5%) = cash $89.87 + open coins $5.65 (started $100.00)
- Closed trades: 9 | wins 2 | open 1
- Profit: -$4.39 | average win +$10.02 | average loss -$3.49
- Profit without the single best trade: -$15.91
- How trades ended: stop loss 7, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| QOGE | 12-03 19:35 | $5.74 | -1% |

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

**Alert scorecard** (564 FOMO alerts logged, 10 bought; 143 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 480 | -15% | -23% | 27% | -40% | -14% |
| 6 hours | 273 | -24% | -28% | 33% | -66% | -23% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 216 | -18% | -20% | 26% |
| 1 hour | Not trending | 264 | -12% | -25% | 28% |
| 1 hour | Graduated | 410 | -3% | -18% | 30% |
| 1 hour | Still bonding | 70 | -81% | -100% | 9% |
| 6 hours | Trending | 128 | -23% | -24% | 33% |
| 6 hours | Not trending | 145 | -24% | -31% | 34% |
| 6 hours | Graduated | 239 | -14% | -20% | 38% |
| 6 hours | Still bonding | 34 | -91% | -100% | 3% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 207 | +4% | -20% | 28% |
| 1 hour | Not copycat | 273 | -29% | -25% | 27% |
| 6 hours | Copycat | 106 | -25% | -39% | 26% |
| 6 hours | Not copycat | 167 | -23% | -20% | 38% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 171 | -18% | -46% | -26% | -39% | - | - |
| skip: under … FOMO traders | 143 | -9% | -38% | -27% | -51% | - | - |
| skip: top traders already selling | 131 | -19% | -46% | -34% | -54% | - | - |
| skip: coin is … min old | 123 | -6% | -10% | -22% | -32% | - | - |
| skip: market cap $… outside range | 89 | -4% | -2% | +3% | +6% | - | - |
| skip: liquidity only $… | 21 | -70% | -100% | -84% | -100% | - | - |
| skip: top traders only bought $… | 11 | +0% | -1% | -17% | -5% | - | - |
| skip: no DEX Screener price yet | 6 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
