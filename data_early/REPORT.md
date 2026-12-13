# Paper-trading scoreboard

Updated 2026-12-13 20:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $28.97 (-71.0%) = cash $28.97 + open coins $0.00 (started $100.00)
- Closed trades: 169 | wins 43 | open 0
- Profit: -$71.03 | average win +$4.57 | average loss -$2.12
- Profit without the single best trade: -$83.67
- How trades ended: stop loss 125, take profit 42, time limit 2

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-12 22:55 | GAS | -$1.36 | stop loss (-61%) |
| 12-12 22:35 | AUAI | -$0.98 | stop loss (-43%) |
| 12-12 23:30 | NWB | -$1.17 | stop loss (-56%) |
| 12-13 02:35 | Bankpocalypse | -$1.09 | stop loss (-53%) |
| 12-13 09:35 | Floor | -$0.84 | stop loss (-41%) |
| 12-13 10:40 | Linda | -$0.87 | stop loss (-42%) |
| 12-13 10:50 | BOUNCER | +$2.68 | take profit (+139%) |
| 12-13 12:50 | STAY | -$1.73 | stop loss (-86%) |
| 12-13 14:20 | FUCKOFF | -$1.29 | stop loss (-64%) |
| 12-13 13:50 | PUMEGLE | -$1.02 | stop loss (-50%) |

**Alert scorecard** (8658 FOMO alerts logged, 169 bought; 3243 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7807 | -23% | -30% | 26% | +14% | -23% |
| 6 hours | 7630 | -38% | -56% | 18% | -31% | -38% |
| 24 hours | 7228 | -43% | -74% | 13% | -21% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3106 | -14% | -20% | 28% |
| 1 hour | Not trending | 4697 | -28% | -41% | 24% |
| 1 hour | Graduated | 6077 | -12% | -18% | 30% |
| 1 hour | Still bonding | 1726 | -59% | -100% | 10% |
| 6 hours | Trending | 3042 | -32% | -47% | 19% |
| 6 hours | Not trending | 4584 | -42% | -65% | 18% |
| 6 hours | Graduated | 5942 | -30% | -42% | 22% |
| 6 hours | Still bonding | 1684 | -67% | -100% | 8% |
| 24 hours | Trending | 2856 | -37% | -68% | 14% |
| 24 hours | Not trending | 4368 | -47% | -78% | 13% |
| 24 hours | Graduated | 5629 | -35% | -63% | 15% |
| 24 hours | Still bonding | 1595 | -69% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2773 | -12% | -17% | 31% |
| 1 hour | Not copycat | 5034 | -28% | -40% | 23% |
| 6 hours | Copycat | 2720 | -28% | -42% | 22% |
| 6 hours | Not copycat | 4910 | -43% | -66% | 16% |
| 24 hours | Copycat | 2595 | -32% | -69% | 12% |
| 24 hours | Not copycat | 4633 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3243 | -18% | -33% | +514% | -68% | -44% | -85% |
| skip: only … top traders still holding | 2685 | -40% | -63% | -54% | -79% | -53% | -86% |
| skip: top traders already selling | 2379 | -24% | -40% | -43% | -69% | -54% | -82% |
| skip: coin is … min old | 1476 | -4% | -9% | -17% | -26% | -25% | -52% |
| skip: market cap $… outside range | 773 | -4% | -1% | -10% | -6% | -20% | -18% |
| skip: liquidity only $… | 447 | -29% | -100% | -48% | -100% | -50% | -100% |
| skip: no DEX Screener price yet | 321 | - | - | - | - | - | - |
| skip: top traders only bought $… | 304 | -22% | -6% | -24% | -10% | -30% | -34% |
| skip: already holding it | 58 | +22% | -32% | -47% | -74% | +6% | -89% |
| skip: already up …% since the alert | 19 | -17% | -51% | -77% | -87% | -88% | -93% |
| skip: bought it recently | 19 | -16% | -41% | -56% | -68% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
