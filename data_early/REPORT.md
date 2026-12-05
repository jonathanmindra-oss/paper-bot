# Paper-trading scoreboard

Updated 2026-12-05 04:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $70.70 (-29.3%) = cash $66.32 + open coins $4.38 (started $100.00)
- Closed trades: 45 | wins 11 | open 1
- Profit: -$29.14 | average win +$7.80 | average loss -$3.38
- Profit without the single best trade: -$41.78
- How trades ended: stop loss 34, take profit 11

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| safecoin | 12-05 03:00 | $4.54 | -3% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 21:15 | luticoin | -$2.27 | stop loss (-40%) |
| 12-04 21:25 | WAGIES | -$4.36 | stop loss (-81%) |
| 12-04 21:45 | qCAT | -$2.17 | stop loss (-42%) |
| 12-04 22:05 | $Aureus | -$2.32 | stop loss (-46%) |
| 12-05 00:15 | PI | -$3.76 | stop loss (-78%) |
| 12-05 00:55 | RETARDMAXXING | -$2.37 | stop loss (-51%) |
| 12-05 00:45 | 8qaUqpEv | +$4.61 | take profit (+105%) |
| 12-05 02:40 | 56A4As1E | -$3.07 | stop loss (-64%) |
| 12-05 03:55 | DOOMO | -$2.73 | stop loss (-59%) |
| 12-05 03:30 | i=nu | -$2.06 | stop loss (-44%) |

**Alert scorecard** (1927 FOMO alerts logged, 46 bought; 549 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1740 | -11% | -28% | 26% | +85% | -13% |
| 6 hours | 1466 | -41% | -56% | 19% | -41% | -41% |
| 24 hours | 898 | -31% | -69% | 14% | +56% | -33% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 692 | -16% | -24% | 25% |
| 1 hour | Not trending | 1048 | -7% | -32% | 26% |
| 1 hour | Graduated | 1414 | -9% | -18% | 29% |
| 1 hour | Still bonding | 326 | -19% | -100% | 11% |
| 6 hours | Trending | 611 | -37% | -47% | 18% |
| 6 hours | Not trending | 855 | -45% | -62% | 19% |
| 6 hours | Graduated | 1179 | -32% | -44% | 22% |
| 6 hours | Still bonding | 287 | -79% | -100% | 5% |
| 24 hours | Trending | 390 | -24% | -71% | 13% |
| 24 hours | Not trending | 508 | -36% | -66% | 14% |
| 24 hours | Graduated | 746 | -22% | -61% | 15% |
| 24 hours | Still bonding | 152 | -76% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 793 | -14% | -19% | 28% |
| 1 hour | Not copycat | 947 | -8% | -40% | 24% |
| 6 hours | Copycat | 653 | -37% | -46% | 18% |
| 6 hours | Not copycat | 813 | -45% | -67% | 19% |
| 24 hours | Copycat | 397 | -16% | -70% | 10% |
| 24 hours | Not copycat | 501 | -43% | -67% | 17% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 575 | -43% | -71% | -60% | -83% | -17% | -82% |
| skip: under … FOMO traders | 549 | -19% | -35% | +3697% | -69% | -61% | -85% |
| skip: top traders already selling | 518 | -23% | -38% | -49% | -68% | -69% | -85% |
| skip: coin is … min old | 318 | -4% | -8% | -19% | -30% | -13% | -55% |
| skip: market cap $… outside range | 250 | -4% | -2% | -3% | -3% | -16% | -10% |
| skip: liquidity only $… | 86 | +149% | -100% | -83% | -100% | -70% | -94% |
| skip: top traders only bought $… | 67 | -11% | -4% | -13% | -2% | -23% | -24% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: already holding it | 19 | +78% | -28% | -33% | -82% | +339% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 4 | -19% | -21% | -61% | -49% | -95% | -94% |
| skip: already up …% since the alert | 3 | +106% | -51% | -76% | -70% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
