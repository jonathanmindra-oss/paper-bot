# Paper-trading scoreboard

Updated 2026-12-03 14:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $112.12 (+12.1%) = cash $95.27 + open coins $16.85 (started $100.00)
- Closed trades: 5 | wins 2 | open 2
- Profit: +$8.10 | average win +$10.02 | average loss -$3.98
- Profit without the single best trade: -$3.42
- How trades ended: stop loss 3, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BPAD | 12-03 13:30 | $6.34 | +79% |
| LMEOW | 12-03 14:40 | $6.49 | -14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |

**Alert scorecard** (344 FOMO alerts logged, 7 bought; 102 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 278 | -21% | -18% | 29% | -3% | -21% |
| 6 hours | 152 | -13% | -24% | 36% | -91% | -13% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 128 | -18% | -19% | 27% |
| 1 hour | Not trending | 150 | -23% | -17% | 31% |
| 1 hour | Graduated | 243 | -11% | -14% | 33% |
| 1 hour | Still bonding | 35 | -90% | -100% | 3% |
| 6 hours | Trending | 78 | -17% | -27% | 40% |
| 6 hours | Not trending | 74 | -9% | -23% | 32% |
| 6 hours | Graduated | 144 | -8% | -22% | 38% |
| 6 hours | Still bonding | 8 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 109 | -14% | -18% | 28% |
| 1 hour | Not copycat | 169 | -25% | -19% | 30% |
| 6 hours | Copycat | 53 | -16% | -37% | 28% |
| 6 hours | Not copycat | 99 | -12% | -19% | 40% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 102 | -2% | -33% | +3% | -36% | - | - |
| skip: only … top traders still holding | 88 | -30% | -31% | +5% | -17% | - | - |
| skip: market cap $… outside range | 76 | -5% | -3% | +9% | +10% | - | - |
| skip: top traders already selling | 74 | -34% | -56% | -21% | -43% | - | - |
| skip: coin is … min old | 69 | -4% | -12% | -18% | -31% | - | - |
| skip: liquidity only $… | 16 | -79% | -100% | -91% | -100% | - | - |
| skip: top traders only bought $… | 7 | -0% | -1% | -78% | -78% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 1 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
