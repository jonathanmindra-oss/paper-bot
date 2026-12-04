# Paper-trading scoreboard

Updated 2026-12-04 20:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $95.69 (-4.3%) = cash $84.68 + open coins $11.01 (started $100.00)
- Closed trades: 33 | wins 10 | open 2
- Profit: -$2.12 | average win +$8.12 | average loss -$3.62
- Profit without the single best trade: -$14.76
- How trades ended: stop loss 23, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | -3% |
| CHAIN | 12-04 16:10 | $6.22 | -31% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 12:35 | Speter | +$9.57 | take profit (+150%) |
| 12-04 12:55 | Lucy | -$3.35 | stop loss (-50%) |
| 12-04 12:40 | Doomo | -$3.07 | stop loss (-46%) |
| 12-04 13:55 | Blindbench | -$4.07 | stop loss (-59%) |
| 12-04 14:00 | AEQUOR | +$6.59 | take profit (+101%) |
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |

**Alert scorecard** (1498 FOMO alerts logged, 35 bought; 440 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1369 | -24% | -29% | 25% | +1% | -24% |
| 6 hours | 1153 | -39% | -54% | 21% | -29% | -39% |
| 24 hours | 534 | -41% | -58% | 17% | -77% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 565 | -19% | -24% | 24% |
| 1 hour | Not trending | 804 | -26% | -37% | 26% |
| 1 hour | Graduated | 1100 | -12% | -20% | 29% |
| 1 hour | Still bonding | 269 | -71% | -100% | 12% |
| 6 hours | Trending | 477 | -36% | -48% | 20% |
| 6 hours | Not trending | 676 | -41% | -58% | 22% |
| 6 hours | Graduated | 947 | -30% | -42% | 24% |
| 6 hours | Still bonding | 206 | -81% | -100% | 5% |
| 24 hours | Trending | 238 | -35% | -57% | 16% |
| 24 hours | Not trending | 296 | -46% | -58% | 18% |
| 24 hours | Graduated | 454 | -33% | -49% | 18% |
| 24 hours | Still bonding | 80 | -83% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 602 | -12% | -18% | 28% |
| 1 hour | Not copycat | 767 | -33% | -43% | 24% |
| 6 hours | Copycat | 511 | -38% | -46% | 20% |
| 6 hours | Not copycat | 642 | -40% | -61% | 22% |
| 24 hours | Copycat | 228 | -52% | -62% | 11% |
| 24 hours | Not copycat | 306 | -32% | -54% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 474 | -40% | -71% | -59% | -81% | -58% | -79% |
| skip: under … FOMO traders | 440 | -20% | -37% | +4853% | -64% | -60% | -84% |
| skip: top traders already selling | 378 | -27% | -40% | -48% | -69% | -67% | -85% |
| skip: coin is … min old | 255 | -8% | -14% | -22% | -31% | -10% | -45% |
| skip: market cap $… outside range | 185 | -4% | -2% | +0% | -1% | -11% | -6% |
| skip: liquidity only $… | 65 | -67% | -100% | -83% | -100% | -84% | -100% |
| skip: top traders only bought $… | 46 | -13% | -3% | -12% | -2% | -0% | -0% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +88% | -18% | -8% | -92% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
