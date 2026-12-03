# Paper-trading scoreboard

Updated 2026-12-03 18:35 UTC. Fake money only.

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

**Alert scorecard** (522 FOMO alerts logged, 9 bought; 140 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 437 | -13% | -21% | 28% | -40% | -12% |
| 6 hours | 235 | -22% | -28% | 34% | -84% | -21% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 193 | -17% | -19% | 28% |
| 1 hour | Not trending | 244 | -10% | -24% | 28% |
| 1 hour | Graduated | 374 | -1% | -15% | 32% |
| 1 hour | Still bonding | 63 | -81% | -100% | 8% |
| 6 hours | Trending | 115 | -22% | -28% | 35% |
| 6 hours | Not trending | 120 | -22% | -28% | 34% |
| 6 hours | Graduated | 207 | -13% | -20% | 39% |
| 6 hours | Still bonding | 28 | -89% | -100% | 4% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 187 | +10% | -18% | 29% |
| 1 hour | Not copycat | 250 | -29% | -24% | 28% |
| 6 hours | Copycat | 88 | -26% | -40% | 26% |
| 6 hours | Not copycat | 147 | -20% | -20% | 39% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 163 | -14% | -49% | -19% | -35% | - | - |
| skip: under … FOMO traders | 140 | -5% | -34% | -25% | -51% | - | - |
| skip: top traders already selling | 125 | -17% | -47% | -31% | -47% | - | - |
| skip: coin is … min old | 105 | -5% | -8% | -20% | -31% | - | - |
| skip: market cap $… outside range | 82 | -5% | -3% | +3% | +7% | - | - |
| skip: liquidity only $… | 21 | -69% | -100% | -83% | -95% | - | - |
| skip: top traders only bought $… | 9 | +0% | -1% | -14% | +18% | - | - |
| skip: no DEX Screener price yet | 6 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
