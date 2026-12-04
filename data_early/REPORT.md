# Paper-trading scoreboard

Updated 2026-12-04 21:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $82.56 (-17.4%) = cash $77.61 + open coins $4.95 (started $100.00)
- Closed trades: 38 | wins 10 | open 1
- Profit: -$17.44 | average win +$8.12 | average loss -$3.52
- Profit without the single best trade: -$30.08
- How trades ended: stop loss 28, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| $Aureus | 12-04 21:50 | $4.95 | +0% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 14:00 | AEQUOR | +$6.59 | take profit (+101%) |
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |
| 12-04 20:05 | CHAIN | -$3.53 | stop loss (-56%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |
| 12-04 21:15 | luticoin | -$2.27 | stop loss (-40%) |
| 12-04 21:25 | WAGIES | -$4.36 | stop loss (-81%) |
| 12-04 21:45 | qCAT | -$2.17 | stop loss (-42%) |

**Alert scorecard** (1568 FOMO alerts logged, 39 bought; 458 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1431 | -23% | -28% | 26% | +0% | -24% |
| 6 hours | 1263 | -40% | -55% | 20% | -33% | -40% |
| 24 hours | 618 | -39% | -63% | 16% | -81% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 591 | -19% | -22% | 25% |
| 1 hour | Not trending | 840 | -26% | -37% | 27% |
| 1 hour | Graduated | 1151 | -12% | -18% | 30% |
| 1 hour | Still bonding | 280 | -70% | -100% | 12% |
| 6 hours | Trending | 529 | -36% | -49% | 19% |
| 6 hours | Not trending | 734 | -44% | -60% | 20% |
| 6 hours | Graduated | 1023 | -31% | -44% | 23% |
| 6 hours | Still bonding | 240 | -81% | -100% | 5% |
| 24 hours | Trending | 274 | -40% | -63% | 14% |
| 24 hours | Not trending | 344 | -38% | -63% | 17% |
| 24 hours | Graduated | 528 | -32% | -55% | 16% |
| 24 hours | Still bonding | 90 | -76% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 637 | -12% | -18% | 29% |
| 1 hour | Not copycat | 794 | -32% | -41% | 24% |
| 6 hours | Copycat | 562 | -37% | -47% | 19% |
| 6 hours | Not copycat | 701 | -43% | -65% | 21% |
| 24 hours | Copycat | 259 | -43% | -69% | 10% |
| 24 hours | Not copycat | 359 | -36% | -58% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 492 | -41% | -72% | -61% | -81% | -38% | -81% |
| skip: under … FOMO traders | 458 | -20% | -37% | +4530% | -67% | -62% | -84% |
| skip: top traders already selling | 395 | -27% | -40% | -48% | -69% | -68% | -86% |
| skip: coin is … min old | 266 | -5% | -11% | -17% | -29% | -13% | -48% |
| skip: market cap $… outside range | 196 | -4% | -1% | -1% | -2% | -13% | -8% |
| skip: liquidity only $… | 69 | -63% | -100% | -85% | -100% | -79% | -95% |
| skip: top traders only bought $… | 49 | -11% | -3% | -11% | -1% | -11% | -5% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 18 | +88% | -18% | -25% | -79% | -91% | -91% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: already up …% since the alert | 3 | +192% | +192% | -79% | -79% | -95% | -95% |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
