# Paper-trading scoreboard

Updated 2026-12-03 20:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $84.42 (-15.6%) = cash $76.04 + open coins $8.38 (started $100.00)
- Closed trades: 11 | wins 2 | open 2
- Profit: -$13.28 | average win +$10.02 | average loss -$3.70
- Profit without the single best trade: -$24.80
- How trades ended: stop loss 9, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 8GG8S9iV | 12-03 20:35 | $5.48 | -16% |
| BTC | 12-03 20:45 | $5.20 | -27% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |
| 12-03 15:20 | BPAD | -$2.98 | stop loss (-46%) |
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |
| 12-03 14:55 | LMEOW | -$3.02 | stop loss (-45%) |
| 12-03 15:55 | BCAT | -$3.72 | stop loss (-58%) |
| 12-03 17:30 | BITCOPE | -$2.77 | stop loss (-46%) |
| 12-03 19:40 | QOGE | -$4.22 | stop loss (-73%) |
| 12-03 20:45 | ClownFlare | -$4.67 | stop loss (-85%) |

**Alert scorecard** (611 FOMO alerts logged, 13 bought; 158 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 525 | -15% | -21% | 28% | -46% | -14% |
| 6 hours | 321 | -26% | -28% | 33% | -78% | -25% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 232 | -17% | -20% | 26% |
| 1 hour | Not trending | 293 | -13% | -24% | 30% |
| 1 hour | Graduated | 446 | -4% | -16% | 31% |
| 1 hour | Still bonding | 79 | -75% | -100% | 14% |
| 6 hours | Trending | 142 | -23% | -22% | 33% |
| 6 hours | Not trending | 179 | -29% | -31% | 33% |
| 6 hours | Graduated | 279 | -16% | -18% | 38% |
| 6 hours | Still bonding | 42 | -92% | -100% | 2% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 225 | +2% | -18% | 28% |
| 1 hour | Not copycat | 300 | -28% | -23% | 28% |
| 6 hours | Copycat | 120 | -23% | -37% | 31% |
| 6 hours | Not copycat | 201 | -28% | -22% | 34% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 187 | -20% | -47% | -33% | -46% | - | - |
| skip: under … FOMO traders | 158 | -11% | -39% | -28% | -55% | - | - |
| skip: top traders already selling | 144 | -21% | -49% | -39% | -57% | - | - |
| skip: coin is … min old | 129 | -4% | -5% | -21% | -31% | - | - |
| skip: market cap $… outside range | 93 | -4% | -2% | +4% | +5% | - | - |
| skip: liquidity only $… | 24 | -70% | -100% | -85% | -100% | - | - |
| skip: top traders only bought $… | 13 | +2% | +1% | -4% | +16% | - | - |
| skip: no DEX Screener price yet | 6 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
