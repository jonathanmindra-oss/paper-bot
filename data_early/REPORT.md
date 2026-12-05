# Paper-trading scoreboard

Updated 2026-12-05 00:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $80.17 (-19.8%) = cash $75.43 + open coins $4.74 (started $100.00)
- Closed trades: 39 | wins 10 | open 1
- Profit: -$19.76 | average win +$8.12 | average loss -$3.48
- Profit without the single best trade: -$32.40
- How trades ended: stop loss 29, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PI | 12-05 00:10 | $4.81 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |
| 12-04 20:05 | CHAIN | -$3.53 | stop loss (-56%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |
| 12-04 21:15 | luticoin | -$2.27 | stop loss (-40%) |
| 12-04 21:25 | WAGIES | -$4.36 | stop loss (-81%) |
| 12-04 21:45 | qCAT | -$2.17 | stop loss (-42%) |
| 12-04 22:05 | $Aureus | -$2.32 | stop loss (-46%) |

**Alert scorecard** (1685 FOMO alerts logged, 40 bought; 505 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1512 | -23% | -28% | 26% | -5% | -24% |
| 6 hours | 1332 | -41% | -56% | 19% | -36% | -41% |
| 24 hours | 741 | -24% | -62% | 15% | +96% | -27% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 624 | -19% | -23% | 25% |
| 1 hour | Not trending | 888 | -26% | -36% | 27% |
| 1 hour | Graduated | 1219 | -12% | -18% | 29% |
| 1 hour | Still bonding | 293 | -70% | -100% | 12% |
| 6 hours | Trending | 553 | -36% | -48% | 19% |
| 6 hours | Not trending | 779 | -44% | -62% | 20% |
| 6 hours | Graduated | 1072 | -31% | -44% | 23% |
| 6 hours | Still bonding | 260 | -79% | -100% | 5% |
| 24 hours | Trending | 314 | -13% | -63% | 14% |
| 24 hours | Not trending | 427 | -33% | -62% | 15% |
| 24 hours | Graduated | 621 | -14% | -54% | 16% |
| 24 hours | Still bonding | 120 | -75% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 673 | -12% | -18% | 29% |
| 1 hour | Not copycat | 839 | -33% | -41% | 24% |
| 6 hours | Copycat | 586 | -36% | -47% | 19% |
| 6 hours | Not copycat | 746 | -44% | -66% | 20% |
| 24 hours | Copycat | 334 | -7% | -66% | 11% |
| 24 hours | Not copycat | 407 | -38% | -57% | 17% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 513 | -41% | -71% | -59% | -81% | -9% | -81% |
| skip: under … FOMO traders | 505 | -21% | -38% | +4173% | -67% | -58% | -83% |
| skip: top traders already selling | 426 | -27% | -41% | -49% | -69% | -66% | -79% |
| skip: coin is … min old | 279 | -4% | -10% | -19% | -31% | -3% | -53% |
| skip: market cap $… outside range | 224 | -4% | -2% | -1% | -2% | -13% | -8% |
| skip: liquidity only $… | 76 | -61% | -100% | -85% | -100% | -76% | -95% |
| skip: top traders only bought $… | 64 | -12% | -4% | -13% | -2% | -13% | -13% |
| skip: no DEX Screener price yet | 34 | - | - | - | - | - | - |
| skip: already holding it | 18 | +78% | -28% | -29% | -80% | +484% | -86% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: already up …% since the alert | 3 | +106% | -51% | -79% | -79% | -95% | -95% |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
