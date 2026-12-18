# Paper-trading scoreboard

Updated 2026-12-18 01:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $23.94 (-76.1%) = cash $21.97 + open coins $1.97 (started $100.00)
- Closed trades: 236 | wins 63 | open 1
- Profit: -$76.03 | average win +$4.01 | average loss -$1.90
- Profit without the single best trade: -$88.67
- How trades ended: stop loss 171, take profit 61, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| COGENT | 12-18 01:55 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 02:30 | MMGA | -$1.77 | stop loss (-88%) |
| 12-17 07:05 | TOYS | -$0.87 | stop loss (-43%) |
| 12-17 14:50 | right | -$1.00 | stop loss (-49%) |
| 12-17 18:25 | SATOSHI | -$0.95 | stop loss (-46%) |
| 12-17 19:05 | pixel | -$0.95 | stop loss (-47%) |
| 12-17 21:50 | eepy | -$0.90 | stop loss (-44%) |
| 12-17 21:35 | MOUSE | -$0.86 | stop loss (-42%) |
| 12-17 22:25 | EARTH | -$1.06 | stop loss (-52%) |
| 12-17 23:50 | Worgl | +$2.49 | take profit (+129%) |
| 12-18 01:15 | edge | +$2.26 | take profit (+117%) |

**Alert scorecard** (12589 FOMO alerts logged, 237 bought; 4681 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11320 | -21% | -28% | 25% | +10% | -22% |
| 6 hours | 11181 | -35% | -54% | 19% | -29% | -35% |
| 24 hours | 10696 | +253% | -72% | 14% | -29% | +259% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4382 | -13% | -18% | 28% |
| 1 hour | Not trending | 6929 | -27% | -39% | 24% |
| 1 hour | Graduated | 8790 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2526 | -59% | -100% | 10% |
| 6 hours | Trending | 4328 | -30% | -43% | 20% |
| 6 hours | Not trending | 6844 | -39% | -63% | 18% |
| 6 hours | Graduated | 8677 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2500 | -66% | -100% | 7% |
| 24 hours | Trending | 4188 | -32% | -66% | 15% |
| 24 hours | Not trending | 6499 | +438% | -77% | 13% |
| 24 hours | Graduated | 8355 | -30% | -62% | 16% |
| 24 hours | Still bonding | 2337 | +1267% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3959 | -9% | -16% | 30% |
| 1 hour | Not copycat | 7361 | -28% | -38% | 23% |
| 6 hours | Copycat | 3923 | -24% | -40% | 22% |
| 6 hours | Not copycat | 7258 | -41% | -64% | 17% |
| 24 hours | Copycat | 3818 | -33% | -67% | 12% |
| 24 hours | Not copycat | 6878 | +413% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4681 | -18% | -30% | +352% | -61% | -43% | -80% |
| skip: only … top traders still holding | 3689 | -42% | -65% | -53% | -80% | -53% | -86% |
| skip: top traders already selling | 3542 | -18% | -40% | -37% | -67% | +967% | -81% |
| skip: coin is … min old | 2180 | -5% | -9% | -16% | -25% | -28% | -51% |
| skip: market cap $… outside range | 1218 | -5% | -2% | -11% | -8% | -16% | -23% |
| skip: liquidity only $… | 648 | -36% | -100% | -56% | -100% | -20% | -100% |
| skip: no DEX Screener price yet | 514 | - | - | - | - | - | - |
| skip: top traders only bought $… | 413 | -17% | -5% | -21% | -11% | -30% | -35% |
| skip: already holding it | 91 | +6% | -27% | -44% | -65% | -20% | -87% |
| skip: already up …% since the alert | 24 | -12% | -37% | -70% | -76% | -87% | -92% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
