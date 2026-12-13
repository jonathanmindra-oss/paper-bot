# Paper-trading scoreboard

Updated 2026-12-13 10:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $30.83 (-69.2%) = cash $29.20 + open coins $1.63 (started $100.00)
- Closed trades: 164 | wins 42 | open 1
- Profit: -$68.80 | average win +$4.62 | average loss -$2.15
- Profit without the single best trade: -$81.44
- How trades ended: stop loss 121, take profit 41, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Linda | 12-13 09:00 | $2.00 | -18% |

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

**Alert scorecard** (8321 FOMO alerts logged, 165 bought; 3143 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7538 | -22% | -30% | 25% | +15% | -23% |
| 6 hours | 7436 | -37% | -56% | 19% | -29% | -37% |
| 24 hours | 6992 | -42% | -74% | 13% | -20% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2998 | -14% | -20% | 28% |
| 1 hour | Not trending | 4536 | -28% | -41% | 24% |
| 1 hour | Graduated | 5877 | -12% | -18% | 30% |
| 1 hour | Still bonding | 1657 | -58% | -100% | 10% |
| 6 hours | Trending | 2950 | -31% | -46% | 20% |
| 6 hours | Not trending | 4482 | -41% | -64% | 18% |
| 6 hours | Graduated | 5797 | -29% | -42% | 22% |
| 6 hours | Still bonding | 1635 | -66% | -100% | 8% |
| 24 hours | Trending | 2760 | -36% | -68% | 14% |
| 24 hours | Not trending | 4228 | -46% | -78% | 13% |
| 24 hours | Graduated | 5443 | -34% | -63% | 15% |
| 24 hours | Still bonding | 1545 | -69% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2707 | -12% | -17% | 31% |
| 1 hour | Not copycat | 4831 | -28% | -40% | 22% |
| 6 hours | Copycat | 2677 | -27% | -41% | 22% |
| 6 hours | Not copycat | 4759 | -43% | -66% | 17% |
| 24 hours | Copycat | 2544 | -31% | -68% | 12% |
| 24 hours | Not copycat | 4448 | -48% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3143 | -17% | -33% | +527% | -67% | -44% | -85% |
| skip: only … top traders still holding | 2579 | -40% | -63% | -54% | -79% | -52% | -86% |
| skip: top traders already selling | 2304 | -25% | -41% | -42% | -69% | -53% | -82% |
| skip: coin is … min old | 1411 | -4% | -9% | -16% | -25% | -23% | -51% |
| skip: market cap $… outside range | 748 | -4% | -1% | -10% | -6% | -19% | -17% |
| skip: liquidity only $… | 426 | -25% | -100% | -47% | -100% | -49% | -100% |
| skip: no DEX Screener price yet | 297 | - | - | - | - | - | - |
| skip: top traders only bought $… | 292 | -21% | -5% | -23% | -10% | -29% | -32% |
| skip: already holding it | 55 | +26% | -31% | -44% | -73% | +8% | -89% |
| skip: already up …% since the alert | 19 | -17% | -51% | -76% | -84% | -88% | -93% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
