# Paper-trading scoreboard

Updated 2026-12-04 19:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $97.61 (-2.4%) = cash $84.68 + open coins $12.93 (started $100.00)
- Closed trades: 33 | wins 10 | open 2
- Profit: -$2.12 | average win +$8.12 | average loss -$3.62
- Profit without the single best trade: -$14.76
- How trades ended: stop loss 23, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | +10% |
| CHAIN | 12-04 16:10 | $6.22 | -15% |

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

**Alert scorecard** (1489 FOMO alerts logged, 35 bought; 436 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1351 | -23% | -29% | 25% | +1% | -24% |
| 6 hours | 1137 | -40% | -54% | 21% | -27% | -41% |
| 24 hours | 516 | -40% | -58% | 18% | -76% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 559 | -19% | -23% | 24% |
| 1 hour | Not trending | 792 | -26% | -37% | 26% |
| 1 hour | Graduated | 1087 | -12% | -19% | 29% |
| 1 hour | Still bonding | 264 | -71% | -100% | 11% |
| 6 hours | Trending | 473 | -36% | -49% | 20% |
| 6 hours | Not trending | 664 | -43% | -58% | 22% |
| 6 hours | Graduated | 937 | -32% | -42% | 24% |
| 6 hours | Still bonding | 200 | -80% | -100% | 6% |
| 24 hours | Trending | 229 | -34% | -58% | 17% |
| 24 hours | Not trending | 287 | -45% | -59% | 18% |
| 24 hours | Graduated | 438 | -33% | -48% | 19% |
| 24 hours | Still bonding | 78 | -82% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 593 | -12% | -18% | 28% |
| 1 hour | Not copycat | 758 | -33% | -43% | 23% |
| 6 hours | Copycat | 505 | -38% | -47% | 20% |
| 6 hours | Not copycat | 632 | -42% | -61% | 22% |
| 24 hours | Copycat | 222 | -52% | -65% | 12% |
| 24 hours | Not copycat | 294 | -31% | -53% | 22% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 472 | -40% | -71% | -59% | -81% | -57% | -79% |
| skip: under … FOMO traders | 436 | -20% | -37% | +4951% | -64% | -60% | -84% |
| skip: top traders already selling | 376 | -27% | -38% | -50% | -69% | -67% | -86% |
| skip: coin is … min old | 251 | -8% | -14% | -22% | -31% | -8% | -42% |
| skip: market cap $… outside range | 184 | -4% | -2% | -4% | -1% | -10% | -6% |
| skip: liquidity only $… | 65 | -67% | -100% | -82% | -100% | -82% | -100% |
| skip: top traders only bought $… | 46 | -13% | -3% | -10% | -1% | -0% | +0% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +88% | -18% | -8% | -92% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
