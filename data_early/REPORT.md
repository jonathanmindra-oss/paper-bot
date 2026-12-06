# Paper-trading scoreboard

Updated 2026-12-06 22:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $59.48 (-40.5%) = cash $55.96 + open coins $3.52 (started $100.00)
- Closed trades: 70 | wins 17 | open 1
- Profit: -$40.47 | average win +$6.62 | average loss -$2.89
- Profit without the single best trade: -$53.11
- How trades ended: stop loss 53, take profit 17

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Cockroach | 12-06 22:20 | $3.57 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 03:10 | TEST | +$4.12 | take profit (+130%) |
| 12-06 03:25 | ALM | -$1.78 | stop loss (-49%) |
| 12-06 04:05 | inbox | +$3.96 | take profit (+120%) |
| 12-06 04:20 | pls | -$1.92 | stop loss (-51%) |
| 12-06 14:15 | Orion | +$5.06 | take profit (+148%) |
| 12-06 16:10 | FAIR | -$1.73 | stop loss (-44%) |
| 12-06 17:15 | ELEPHANT | +$3.95 | take profit (+110%) |
| 12-06 18:50 | abcdef | -$2.34 | stop loss (-58%) |
| 12-06 19:10 | CAT | -$2.52 | stop loss (-65%) |
| 12-06 19:45 | SCUM | -$1.96 | stop loss (-52%) |

**Alert scorecard** (3139 FOMO alerts logged, 71 bought; 1011 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2868 | -17% | -30% | 25% | +41% | -18% |
| 6 hours | 2735 | -36% | -54% | 19% | -30% | -36% |
| 24 hours | 2380 | -40% | -73% | 13% | +17% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1105 | -15% | -23% | 27% |
| 1 hour | Not trending | 1763 | -18% | -38% | 25% |
| 1 hour | Graduated | 2293 | -11% | -18% | 29% |
| 1 hour | Still bonding | 575 | -41% | -100% | 10% |
| 6 hours | Trending | 1038 | -30% | -44% | 19% |
| 6 hours | Not trending | 1697 | -39% | -61% | 19% |
| 6 hours | Graduated | 2175 | -30% | -39% | 22% |
| 6 hours | Still bonding | 560 | -61% | -100% | 7% |
| 24 hours | Trending | 906 | -33% | -66% | 13% |
| 24 hours | Not trending | 1474 | -45% | -78% | 12% |
| 24 hours | Graduated | 1911 | -34% | -62% | 14% |
| 24 hours | Still bonding | 469 | -66% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1159 | -11% | -17% | 30% |
| 1 hour | Not copycat | 1709 | -20% | -44% | 22% |
| 6 hours | Copycat | 1118 | -30% | -36% | 23% |
| 6 hours | Not copycat | 1617 | -40% | -69% | 17% |
| 24 hours | Copycat | 1044 | -37% | -67% | 11% |
| 24 hours | Not copycat | 1336 | -43% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1011 | -16% | -34% | +1857% | -67% | -63% | -86% |
| skip: only … top traders still holding | 1003 | -40% | -68% | -54% | -82% | -53% | -87% |
| skip: top traders already selling | 792 | -23% | -41% | -47% | -66% | -61% | -81% |
| skip: coin is … min old | 563 | -6% | -10% | -13% | -24% | -23% | -53% |
| skip: market cap $… outside range | 328 | -4% | -2% | -7% | -5% | -21% | -16% |
| skip: liquidity only $… | 148 | +54% | -100% | -35% | -100% | -16% | -95% |
| skip: top traders only bought $… | 114 | -16% | -4% | -15% | -8% | -23% | -26% |
| skip: no DEX Screener price yet | 74 | - | - | - | - | - | - |
| skip: already holding it | 26 | +35% | -40% | -45% | -84% | +18% | -94% |
| skip: bought it recently | 8 | -47% | -46% | -74% | -80% | -87% | -92% |
| skip: already up …% since the alert | 6 | +29% | -58% | -80% | -81% | -92% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
