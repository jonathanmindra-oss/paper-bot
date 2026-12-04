# Paper-trading scoreboard

Updated 2026-12-04 21:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $89.01 (-11.0%) = cash $83.74 + open coins $5.27 (started $100.00)
- Closed trades: 36 | wins 10 | open 1
- Profit: -$10.91 | average win +$8.12 | average loss -$3.54
- Profit without the single best trade: -$23.55
- How trades ended: stop loss 26, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| WAGIES | 12-04 21:15 | $5.35 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 20:45 | Suzy | -$2.99 | stop loss (-42%) |
| 12-04 13:55 | Blindbench | -$4.07 | stop loss (-59%) |
| 12-04 14:00 | AEQUOR | +$6.59 | take profit (+101%) |
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |
| 12-04 20:05 | CHAIN | -$3.53 | stop loss (-56%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |
| 12-04 21:15 | luticoin | -$2.27 | stop loss (-40%) |

**Alert scorecard** (1545 FOMO alerts logged, 37 bought; 445 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1404 | -24% | -29% | 26% | +1% | -24% |
| 6 hours | 1223 | -40% | -55% | 20% | -33% | -40% |
| 24 hours | 579 | -43% | -62% | 16% | -82% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 578 | -19% | -24% | 24% |
| 1 hour | Not trending | 826 | -26% | -37% | 27% |
| 1 hour | Graduated | 1129 | -12% | -19% | 29% |
| 1 hour | Still bonding | 275 | -71% | -100% | 11% |
| 6 hours | Trending | 506 | -36% | -49% | 19% |
| 6 hours | Not trending | 717 | -43% | -60% | 21% |
| 6 hours | Graduated | 998 | -31% | -44% | 23% |
| 6 hours | Still bonding | 225 | -81% | -100% | 5% |
| 24 hours | Trending | 255 | -37% | -60% | 15% |
| 24 hours | Not trending | 324 | -48% | -62% | 17% |
| 24 hours | Graduated | 492 | -36% | -53% | 17% |
| 24 hours | Still bonding | 87 | -82% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 623 | -12% | -18% | 28% |
| 1 hour | Not copycat | 781 | -33% | -42% | 24% |
| 6 hours | Copycat | 550 | -38% | -47% | 19% |
| 6 hours | Not copycat | 673 | -42% | -64% | 21% |
| 24 hours | Copycat | 241 | -53% | -66% | 11% |
| 24 hours | Not copycat | 338 | -36% | -57% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 486 | -41% | -73% | -60% | -80% | -59% | -81% |
| skip: under … FOMO traders | 445 | -20% | -37% | +4629% | -64% | -62% | -84% |
| skip: top traders already selling | 388 | -28% | -41% | -49% | -70% | -68% | -86% |
| skip: coin is … min old | 265 | -6% | -13% | -20% | -31% | -11% | -46% |
| skip: market cap $… outside range | 194 | -4% | -1% | -0% | -2% | -11% | -7% |
| skip: liquidity only $… | 66 | -67% | -100% | -83% | -100% | -84% | -98% |
| skip: top traders only bought $… | 49 | -11% | -3% | -12% | -2% | -10% | -1% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +88% | -18% | -25% | -79% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
