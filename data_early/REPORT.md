# Paper-trading scoreboard

Updated 2026-12-06 13:45 UTC. Fake money only.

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

**Alert scorecard** (2893 FOMO alerts logged, 64 bought; 868 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2661 | -16% | -30% | 25% | +47% | -17% |
| 6 hours | 2615 | -37% | -54% | 19% | -30% | -38% |
| 24 hours | 2077 | -38% | -71% | 13% | +32% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1010 | -14% | -23% | 26% |
| 1 hour | Not trending | 1651 | -17% | -37% | 24% |
| 1 hour | Graduated | 2126 | -11% | -19% | 29% |
| 1 hour | Still bonding | 535 | -37% | -100% | 10% |
| 6 hours | Trending | 991 | -35% | -45% | 19% |
| 6 hours | Not trending | 1624 | -39% | -60% | 20% |
| 6 hours | Graduated | 2097 | -30% | -39% | 22% |
| 6 hours | Still bonding | 518 | -67% | -100% | 6% |
| 24 hours | Trending | 808 | -32% | -67% | 13% |
| 24 hours | Not trending | 1269 | -42% | -74% | 13% |
| 24 hours | Graduated | 1668 | -31% | -58% | 15% |
| 24 hours | Still bonding | 409 | -65% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1108 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1553 | -19% | -44% | 22% |
| 6 hours | Copycat | 1093 | -30% | -36% | 24% |
| 6 hours | Not copycat | 1522 | -43% | -68% | 16% |
| 24 hours | Copycat | 953 | -34% | -64% | 11% |
| 24 hours | Not copycat | 1124 | -41% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 931 | -39% | -68% | -59% | -81% | -49% | -87% |
| skip: under … FOMO traders | 868 | -15% | -31% | +1984% | -66% | -63% | -86% |
| skip: top traders already selling | 716 | -23% | -41% | -47% | -65% | -61% | -81% |
| skip: coin is … min old | 527 | -6% | -10% | -14% | -24% | -17% | -46% |
| skip: market cap $… outside range | 309 | -6% | -3% | -7% | -5% | -21% | -16% |
| skip: liquidity only $… | 134 | +67% | -100% | -31% | -100% | -15% | -95% |
| skip: top traders only bought $… | 105 | -14% | -4% | -16% | -10% | -34% | -27% |
| skip: no DEX Screener price yet | 64 | - | - | - | - | - | - |
| skip: already holding it | 24 | +43% | -40% | -43% | -82% | +23% | -94% |
| skip: bought it recently | 8 | -47% | -46% | -74% | -80% | -95% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |
| skip: already up …% since the alert | 5 | +31% | -66% | -81% | -87% | -91% | -92% |

## Coinbase trend rules

- Not started yet.
