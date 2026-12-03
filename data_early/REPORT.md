# Paper-trading scoreboard

Updated 2026-12-03 14:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $102.35 (+2.4%) = cash $93.25 + open coins $9.10 (started $100.00)
- Closed trades: 4 | wins 1 | open 1
- Profit: -$0.41 | average win +$11.52 | average loss -$3.98
- Profit without the single best trade: -$11.93
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BPAD | 12-03 13:30 | $6.34 | +44% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |

**Alert scorecard** (331 FOMO alerts logged, 5 bought; 98 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 265 | -21% | -19% | 29% | -18% | -21% |
| 6 hours | 143 | -13% | -24% | 36% | -91% | -12% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 126 | -19% | -19% | 26% |
| 1 hour | Not trending | 139 | -22% | -17% | 32% |
| 1 hour | Graduated | 231 | -11% | -14% | 33% |
| 1 hour | Still bonding | 34 | -89% | -100% | 3% |
| 6 hours | Trending | 73 | -18% | -33% | 37% |
| 6 hours | Not trending | 70 | -8% | -23% | 34% |
| 6 hours | Graduated | 135 | -8% | -22% | 38% |
| 6 hours | Still bonding | 8 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 102 | -13% | -19% | 30% |
| 1 hour | Not copycat | 163 | -26% | -19% | 29% |
| 6 hours | Copycat | 51 | -15% | -37% | 29% |
| 6 hours | Not copycat | 92 | -12% | -19% | 39% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 98 | -1% | -33% | +6% | -36% | - | - |
| skip: only … top traders still holding | 86 | -29% | -31% | +8% | -16% | - | - |
| skip: market cap $… outside range | 73 | -4% | -3% | +9% | +13% | - | - |
| skip: top traders already selling | 71 | -33% | -56% | -20% | -43% | - | - |
| skip: coin is … min old | 68 | -4% | -14% | -18% | -31% | - | - |
| skip: liquidity only $… | 16 | -79% | -100% | -91% | -100% | - | - |
| skip: top traders only bought $… | 6 | -0% | -1% | -78% | -78% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
