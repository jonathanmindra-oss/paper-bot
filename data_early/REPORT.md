# Paper-trading scoreboard

Updated 2026-12-04 20:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $92.87 (-7.1%) = cash $87.37 + open coins $5.50 (started $100.00)
- Closed trades: 34 | wins 10 | open 1
- Profit: -$5.65 | average win +$8.12 | average loss -$3.62
- Profit without the single best trade: -$18.29
- How trades ended: stop loss 24, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | -21% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 12:55 | Lucy | -$3.35 | stop loss (-50%) |
| 12-04 12:40 | Doomo | -$3.07 | stop loss (-46%) |
| 12-04 13:55 | Blindbench | -$4.07 | stop loss (-59%) |
| 12-04 14:00 | AEQUOR | +$6.59 | take profit (+101%) |
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |
| 12-04 20:05 | CHAIN | -$3.53 | stop loss (-56%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |

**Alert scorecard** (1522 FOMO alerts logged, 35 bought; 442 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1388 | -24% | -30% | 25% | +1% | -25% |
| 6 hours | 1179 | -40% | -55% | 21% | -33% | -40% |
| 24 hours | 546 | -41% | -59% | 17% | -77% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 569 | -20% | -24% | 24% |
| 1 hour | Not trending | 819 | -27% | -37% | 26% |
| 1 hour | Graduated | 1114 | -12% | -19% | 29% |
| 1 hour | Still bonding | 274 | -71% | -100% | 11% |
| 6 hours | Trending | 490 | -37% | -49% | 19% |
| 6 hours | Not trending | 689 | -42% | -59% | 21% |
| 6 hours | Graduated | 967 | -31% | -43% | 24% |
| 6 hours | Still bonding | 212 | -81% | -100% | 5% |
| 24 hours | Trending | 240 | -35% | -57% | 16% |
| 24 hours | Not trending | 306 | -46% | -60% | 18% |
| 24 hours | Graduated | 465 | -34% | -50% | 18% |
| 24 hours | Still bonding | 81 | -83% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 611 | -12% | -18% | 28% |
| 1 hour | Not copycat | 777 | -33% | -43% | 24% |
| 6 hours | Copycat | 526 | -38% | -47% | 19% |
| 6 hours | Not copycat | 653 | -41% | -63% | 22% |
| 24 hours | Copycat | 231 | -52% | -63% | 11% |
| 24 hours | Not copycat | 315 | -33% | -55% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 480 | -41% | -73% | -60% | -81% | -57% | -79% |
| skip: under … FOMO traders | 442 | -20% | -38% | +4758% | -64% | -61% | -84% |
| skip: top traders already selling | 382 | -28% | -41% | -48% | -70% | -67% | -85% |
| skip: coin is … min old | 262 | -8% | -14% | -22% | -31% | -10% | -45% |
| skip: market cap $… outside range | 190 | -4% | -1% | -0% | -2% | -11% | -6% |
| skip: liquidity only $… | 66 | -67% | -100% | -83% | -100% | -84% | -98% |
| skip: top traders only bought $… | 47 | -11% | -3% | -12% | -2% | -6% | -1% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +88% | -18% | -13% | -88% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
