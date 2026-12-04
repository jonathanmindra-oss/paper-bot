# Paper-trading scoreboard

Updated 2026-12-04 21:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $89.62 (-10.4%) = cash $85.88 + open coins $3.74 (started $100.00)
- Closed trades: 35 | wins 10 | open 1
- Profit: -$8.64 | average win +$8.12 | average loss -$3.59
- Profit without the single best trade: -$21.28
- How trades ended: stop loss 25, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| luticoin | 12-04 20:45 | $5.48 | -32% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 12:40 | Doomo | -$3.07 | stop loss (-46%) |
| 12-04 20:45 | Suzy | -$2.99 | stop loss (-42%) |
| 12-04 13:55 | Blindbench | -$4.07 | stop loss (-59%) |
| 12-04 14:00 | AEQUOR | +$6.59 | take profit (+101%) |
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |
| 12-04 20:05 | CHAIN | -$3.53 | stop loss (-56%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |

**Alert scorecard** (1539 FOMO alerts logged, 36 bought; 445 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1393 | -24% | -30% | 25% | +1% | -25% |
| 6 hours | 1213 | -40% | -55% | 20% | -33% | -41% |
| 24 hours | 569 | -43% | -61% | 16% | -82% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 570 | -20% | -24% | 24% |
| 1 hour | Not trending | 823 | -27% | -37% | 26% |
| 1 hour | Graduated | 1118 | -12% | -19% | 29% |
| 1 hour | Still bonding | 275 | -71% | -100% | 11% |
| 6 hours | Trending | 501 | -37% | -49% | 19% |
| 6 hours | Not trending | 712 | -43% | -60% | 21% |
| 6 hours | Graduated | 992 | -31% | -44% | 23% |
| 6 hours | Still bonding | 221 | -81% | -100% | 5% |
| 24 hours | Trending | 250 | -37% | -61% | 15% |
| 24 hours | Not trending | 319 | -48% | -61% | 17% |
| 24 hours | Graduated | 485 | -36% | -53% | 17% |
| 24 hours | Still bonding | 84 | -83% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 615 | -13% | -18% | 28% |
| 1 hour | Not copycat | 778 | -33% | -43% | 24% |
| 6 hours | Copycat | 543 | -39% | -48% | 19% |
| 6 hours | Not copycat | 670 | -42% | -64% | 21% |
| 24 hours | Copycat | 238 | -53% | -66% | 11% |
| 24 hours | Not copycat | 331 | -35% | -56% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 485 | -41% | -73% | -60% | -80% | -59% | -80% |
| skip: under … FOMO traders | 445 | -20% | -38% | +4680% | -64% | -62% | -84% |
| skip: top traders already selling | 387 | -28% | -41% | -49% | -70% | -68% | -86% |
| skip: coin is … min old | 265 | -7% | -14% | -21% | -30% | -11% | -46% |
| skip: market cap $… outside range | 192 | -4% | -1% | -0% | -2% | -11% | -7% |
| skip: liquidity only $… | 66 | -67% | -100% | -83% | -100% | -84% | -98% |
| skip: top traders only bought $… | 48 | -11% | -3% | -12% | -2% | -6% | -1% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +88% | -18% | -25% | -79% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
