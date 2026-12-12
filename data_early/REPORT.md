# Paper-trading scoreboard

Updated 2026-12-12 03:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $33.53 (-66.5%) = cash $32.17 + open coins $1.36 (started $100.00)
- Closed trades: 151 | wins 38 | open 1
- Profit: -$65.78 | average win +$4.87 | average loss -$2.22
- Profit without the single best trade: -$78.42
- How trades ended: stop loss 112, take profit 37, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BRUCE | 12-12 03:35 | $2.05 | -33% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-11 05:05 | keith | -$1.01 | stop loss (-44%) |
| 12-11 13:50 | LIMINAL | -$1.31 | stop loss (-59%) |
| 12-11 17:00 | BfYb7sdw | +$2.17 | take profit (+110%) |
| 12-11 18:35 | Rent | -$1.70 | stop loss (-78%) |
| 12-11 19:25 | TENSO | -$1.27 | stop loss (-60%) |
| 12-11 21:00 | METH | +$2.30 | take profit (+119%) |
| 12-11 23:20 | HASHCOVER | -$1.35 | stop loss (-62%) |
| 12-12 01:30 | SMH | -$1.90 | stop loss (-91%) |
| 12-12 02:15 | EMZMEQ | -$1.28 | stop loss (-63%) |
| 12-12 03:05 | bnbxrpsolanatron | +$2.72 | take profit (+141%) |

**Alert scorecard** (7438 FOMO alerts logged, 152 bought; 2701 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 6796 | -22% | -30% | 25% | +17% | -22% |
| 6 hours | 6605 | -37% | -55% | 19% | -30% | -37% |
| 24 hours | 5950 | -40% | -75% | 14% | -18% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2699 | -14% | -20% | 28% |
| 1 hour | Not trending | 4093 | -27% | -40% | 24% |
| 1 hour | Graduated | 5292 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1500 | -56% | -100% | 10% |
| 6 hours | Trending | 2614 | -31% | -46% | 20% |
| 6 hours | Not trending | 3987 | -40% | -63% | 18% |
| 6 hours | Graduated | 5127 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1474 | -66% | -100% | 8% |
| 24 hours | Trending | 2348 | -33% | -68% | 15% |
| 24 hours | Not trending | 3598 | -44% | -79% | 13% |
| 24 hours | Graduated | 4609 | -32% | -64% | 16% |
| 24 hours | Still bonding | 1337 | -66% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2523 | -11% | -17% | 31% |
| 1 hour | Not copycat | 4273 | -28% | -41% | 22% |
| 6 hours | Copycat | 2485 | -26% | -41% | 23% |
| 6 hours | Not copycat | 4120 | -43% | -66% | 16% |
| 24 hours | Copycat | 2171 | -26% | -69% | 14% |
| 24 hours | Not copycat | 3779 | -47% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2701 | -19% | -33% | +621% | -68% | -44% | -85% |
| skip: only … top traders still holding | 2284 | -40% | -65% | -54% | -80% | -49% | -87% |
| skip: top traders already selling | 2099 | -25% | -40% | -42% | -68% | -51% | -82% |
| skip: coin is … min old | 1275 | -4% | -9% | -16% | -26% | -22% | -52% |
| skip: market cap $… outside range | 669 | -4% | -1% | -9% | -7% | -17% | -13% |
| skip: liquidity only $… | 387 | -21% | -100% | -44% | -100% | -44% | -100% |
| skip: top traders only bought $… | 259 | -19% | -5% | -22% | -9% | -28% | -28% |
| skip: no DEX Screener price yet | 221 | - | - | - | - | - | - |
| skip: already holding it | 51 | +30% | -36% | -45% | -76% | +6% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 16 | -20% | -58% | -78% | -84% | -88% | -92% |
| skip: big-name copycat (…) | 8 | -32% | -67% | -89% | -90% | -86% | -95% |

## Coinbase trend rules

- Not started yet.
