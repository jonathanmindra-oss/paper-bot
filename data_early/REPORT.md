# Paper-trading scoreboard

Updated 2026-12-13 09:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $30.77 (-69.2%) = cash $29.20 + open coins $1.57 (started $100.00)
- Closed trades: 164 | wins 42 | open 1
- Profit: -$68.80 | average win +$4.62 | average loss -$2.15
- Profit without the single best trade: -$81.44
- How trades ended: stop loss 121, take profit 41, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Linda | 12-13 09:00 | $2.00 | -21% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-12 18:30 | Krillion | +$2.07 | take profit (+102%) |
| 12-12 19:20 | Eagle | -$1.72 | stop loss (-76%) |
| 12-12 19:25 | BLOXPAY | +$2.11 | take profit (+103%) |
| 12-12 20:25 | BINARY | -$1.26 | stop loss (-55%) |
| 12-12 19:45 | Reservoir | -$1.83 | stop loss (-80%) |
| 12-12 22:55 | GAS | -$1.36 | stop loss (-61%) |
| 12-12 22:35 | AUAI | -$0.98 | stop loss (-43%) |
| 12-12 23:30 | NWB | -$1.17 | stop loss (-56%) |
| 12-13 02:35 | Bankpocalypse | -$1.09 | stop loss (-53%) |
| 12-13 09:35 | Floor | -$0.84 | stop loss (-41%) |

**Alert scorecard** (8314 FOMO alerts logged, 165 bought; 3142 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7530 | -22% | -30% | 25% | +15% | -23% |
| 6 hours | 7423 | -37% | -56% | 19% | -29% | -38% |
| 24 hours | 6982 | -42% | -74% | 13% | -20% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2990 | -14% | -20% | 28% |
| 1 hour | Not trending | 4536 | -28% | -41% | 24% |
| 1 hour | Graduated | 5869 | -12% | -18% | 30% |
| 1 hour | Still bonding | 1657 | -58% | -100% | 10% |
| 6 hours | Trending | 2948 | -31% | -46% | 20% |
| 6 hours | Not trending | 4471 | -41% | -64% | 18% |
| 6 hours | Graduated | 5786 | -29% | -42% | 22% |
| 6 hours | Still bonding | 1633 | -67% | -100% | 8% |
| 24 hours | Trending | 2759 | -36% | -68% | 14% |
| 24 hours | Not trending | 4219 | -46% | -78% | 13% |
| 24 hours | Graduated | 5434 | -34% | -63% | 15% |
| 24 hours | Still bonding | 1544 | -69% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2706 | -12% | -17% | 31% |
| 1 hour | Not copycat | 4824 | -28% | -40% | 22% |
| 6 hours | Copycat | 2671 | -27% | -41% | 23% |
| 6 hours | Not copycat | 4752 | -43% | -66% | 17% |
| 24 hours | Copycat | 2544 | -31% | -68% | 12% |
| 24 hours | Not copycat | 4438 | -48% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3142 | -17% | -33% | +529% | -67% | -44% | -85% |
| skip: only … top traders still holding | 2579 | -40% | -63% | -54% | -79% | -52% | -86% |
| skip: top traders already selling | 2303 | -25% | -41% | -42% | -69% | -53% | -82% |
| skip: coin is … min old | 1411 | -4% | -9% | -16% | -25% | -23% | -51% |
| skip: market cap $… outside range | 747 | -4% | -1% | -10% | -6% | -19% | -17% |
| skip: liquidity only $… | 423 | -25% | -100% | -47% | -100% | -49% | -100% |
| skip: no DEX Screener price yet | 295 | - | - | - | - | - | - |
| skip: top traders only bought $… | 292 | -21% | -5% | -24% | -10% | -29% | -32% |
| skip: already holding it | 55 | +27% | -32% | -44% | -73% | +8% | -89% |
| skip: already up …% since the alert | 19 | -17% | -51% | -76% | -84% | -88% | -93% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
