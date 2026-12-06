# Paper-trading scoreboard

Updated 2026-12-06 11:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $59.07 (-40.9%) = cash $59.07 + open coins $0.00 (started $100.00)
- Closed trades: 64 | wins 15 | open 0
- Profit: -$40.93 | average win +$6.90 | average loss -$2.95
- Profit without the single best trade: -$53.57
- How trades ended: stop loss 49, take profit 15

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 20:20 | Realcoin | -$2.08 | stop loss (-52%) |
| 12-05 20:40 | DIC | -$2.06 | stop loss (-54%) |
| 12-05 22:45 | worth | -$1.79 | stop loss (-48%) |
| 12-05 23:10 | POLYBEAR | -$1.48 | stop loss (-40%) |
| 12-05 23:35 | INU | -$1.56 | stop loss (-44%) |
| 12-06 02:05 | CHUCHU | -$1.47 | stop loss (-43%) |
| 12-06 03:10 | TEST | +$4.12 | take profit (+130%) |
| 12-06 03:25 | ALM | -$1.78 | stop loss (-49%) |
| 12-06 04:05 | inbox | +$3.96 | take profit (+120%) |
| 12-06 04:20 | pls | -$1.92 | stop loss (-51%) |

**Alert scorecard** (2833 FOMO alerts logged, 64 bought; 856 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2619 | -16% | -30% | 25% | +47% | -18% |
| 6 hours | 2593 | -37% | -54% | 19% | -30% | -38% |
| 24 hours | 2003 | -37% | -70% | 13% | +32% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 992 | -16% | -23% | 26% |
| 1 hour | Not trending | 1627 | -16% | -37% | 25% |
| 1 hour | Graduated | 2101 | -10% | -19% | 29% |
| 1 hour | Still bonding | 518 | -41% | -100% | 10% |
| 6 hours | Trending | 984 | -36% | -45% | 18% |
| 6 hours | Not trending | 1609 | -39% | -60% | 20% |
| 6 hours | Graduated | 2078 | -30% | -39% | 22% |
| 6 hours | Still bonding | 515 | -67% | -100% | 6% |
| 24 hours | Trending | 788 | -31% | -66% | 13% |
| 24 hours | Not trending | 1215 | -41% | -73% | 13% |
| 24 hours | Graduated | 1620 | -31% | -58% | 15% |
| 24 hours | Still bonding | 383 | -63% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1095 | -12% | -18% | 30% |
| 1 hour | Not copycat | 1524 | -20% | -44% | 22% |
| 6 hours | Copycat | 1084 | -30% | -36% | 23% |
| 6 hours | Not copycat | 1509 | -43% | -68% | 16% |
| 24 hours | Copycat | 919 | -33% | -62% | 11% |
| 24 hours | Not copycat | 1084 | -41% | -78% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 912 | -42% | -68% | -58% | -81% | -48% | -88% |
| skip: under … FOMO traders | 856 | -15% | -31% | +1991% | -66% | -62% | -84% |
| skip: top traders already selling | 702 | -23% | -40% | -48% | -65% | -61% | -81% |
| skip: coin is … min old | 520 | -6% | -10% | -14% | -23% | -16% | -46% |
| skip: market cap $… outside range | 294 | -6% | -3% | -7% | -5% | -21% | -16% |
| skip: liquidity only $… | 129 | +71% | -100% | -30% | -100% | -12% | -95% |
| skip: top traders only bought $… | 105 | -14% | -4% | -20% | -11% | -30% | -24% |
| skip: no DEX Screener price yet | 64 | - | - | - | - | - | - |
| skip: already holding it | 24 | +43% | -40% | -43% | -82% | +23% | -94% |
| skip: bought it recently | 8 | -47% | -46% | -74% | -80% | -95% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |
| skip: already up …% since the alert | 5 | +31% | -66% | -81% | -87% | -91% | -92% |

## Coinbase trend rules

- Not started yet.
