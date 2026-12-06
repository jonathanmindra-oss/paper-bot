# Paper-trading scoreboard

Updated 2026-12-06 16:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $62.99 (-37.0%) = cash $60.28 + open coins $2.71 (started $100.00)
- Closed trades: 65 | wins 16 | open 1
- Profit: -$35.87 | average win +$6.79 | average loss -$2.95
- Profit without the single best trade: -$48.51
- How trades ended: stop loss 49, take profit 16

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| FAIR | 12-06 15:45 | $3.85 | -29% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 20:40 | DIC | -$2.06 | stop loss (-54%) |
| 12-05 22:45 | worth | -$1.79 | stop loss (-48%) |
| 12-05 23:10 | POLYBEAR | -$1.48 | stop loss (-40%) |
| 12-05 23:35 | INU | -$1.56 | stop loss (-44%) |
| 12-06 02:05 | CHUCHU | -$1.47 | stop loss (-43%) |
| 12-06 03:10 | TEST | +$4.12 | take profit (+130%) |
| 12-06 03:25 | ALM | -$1.78 | stop loss (-49%) |
| 12-06 04:05 | inbox | +$3.96 | take profit (+120%) |
| 12-06 04:20 | pls | -$1.92 | stop loss (-51%) |
| 12-06 14:15 | Orion | +$5.06 | take profit (+148%) |

**Alert scorecard** (2943 FOMO alerts logged, 66 bought; 909 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2704 | -16% | -30% | 25% | +50% | -18% |
| 6 hours | 2619 | -37% | -54% | 19% | -30% | -38% |
| 24 hours | 2136 | -38% | -71% | 13% | +32% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1025 | -14% | -23% | 26% |
| 1 hour | Not trending | 1679 | -17% | -38% | 24% |
| 1 hour | Graduated | 2157 | -10% | -19% | 29% |
| 1 hour | Still bonding | 547 | -38% | -100% | 10% |
| 6 hours | Trending | 992 | -35% | -45% | 19% |
| 6 hours | Not trending | 1627 | -39% | -60% | 20% |
| 6 hours | Graduated | 2101 | -30% | -39% | 22% |
| 6 hours | Still bonding | 518 | -67% | -100% | 6% |
| 24 hours | Trending | 825 | -31% | -66% | 13% |
| 24 hours | Not trending | 1311 | -42% | -75% | 13% |
| 24 hours | Graduated | 1712 | -31% | -59% | 15% |
| 24 hours | Still bonding | 424 | -64% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1115 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1589 | -19% | -43% | 22% |
| 6 hours | Copycat | 1095 | -30% | -36% | 23% |
| 6 hours | Not copycat | 1524 | -43% | -68% | 16% |
| 24 hours | Copycat | 970 | -35% | -64% | 11% |
| 24 hours | Not copycat | 1166 | -41% | -78% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 947 | -40% | -69% | -59% | -81% | -50% | -87% |
| skip: under … FOMO traders | 909 | -15% | -31% | +1981% | -66% | -64% | -86% |
| skip: top traders already selling | 725 | -23% | -41% | -47% | -65% | -61% | -81% |
| skip: coin is … min old | 538 | -6% | -10% | -14% | -24% | -18% | -48% |
| skip: market cap $… outside range | 313 | -5% | -3% | -7% | -5% | -21% | -16% |
| skip: liquidity only $… | 138 | +66% | -100% | -31% | -100% | -12% | -95% |
| skip: top traders only bought $… | 107 | -15% | -4% | -16% | -9% | -28% | -25% |
| skip: no DEX Screener price yet | 64 | - | - | - | - | - | - |
| skip: already holding it | 25 | +43% | -40% | -43% | -82% | +23% | -94% |
| skip: bought it recently | 8 | -47% | -46% | -74% | -80% | -95% | -93% |
| skip: already up …% since the alert | 6 | +31% | -66% | -81% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
