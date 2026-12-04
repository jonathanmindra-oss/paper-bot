# Paper-trading scoreboard

Updated 2026-12-04 20:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $92.78 (-7.2%) = cash $87.37 + open coins $5.41 (started $100.00)
- Closed trades: 34 | wins 10 | open 1
- Profit: -$5.65 | average win +$8.12 | average loss -$3.62
- Profit without the single best trade: -$18.29
- How trades ended: stop loss 24, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | -22% |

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

**Alert scorecard** (1525 FOMO alerts logged, 35 bought; 443 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1390 | -24% | -30% | 25% | +1% | -25% |
| 6 hours | 1188 | -40% | -55% | 20% | -33% | -40% |
| 24 hours | 551 | -42% | -60% | 17% | -81% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 569 | -20% | -24% | 24% |
| 1 hour | Not trending | 821 | -27% | -37% | 26% |
| 1 hour | Graduated | 1116 | -12% | -19% | 29% |
| 1 hour | Still bonding | 274 | -71% | -100% | 11% |
| 6 hours | Trending | 493 | -36% | -49% | 19% |
| 6 hours | Not trending | 695 | -43% | -60% | 21% |
| 6 hours | Graduated | 973 | -31% | -43% | 24% |
| 6 hours | Still bonding | 215 | -81% | -100% | 5% |
| 24 hours | Trending | 242 | -35% | -59% | 16% |
| 24 hours | Not trending | 309 | -47% | -61% | 17% |
| 24 hours | Graduated | 469 | -34% | -51% | 18% |
| 24 hours | Still bonding | 82 | -83% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 612 | -13% | -18% | 28% |
| 1 hour | Not copycat | 778 | -33% | -43% | 24% |
| 6 hours | Copycat | 531 | -38% | -48% | 19% |
| 6 hours | Not copycat | 657 | -41% | -63% | 22% |
| 24 hours | Copycat | 233 | -53% | -64% | 11% |
| 24 hours | Not copycat | 318 | -34% | -55% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 482 | -41% | -72% | -60% | -82% | -58% | -80% |
| skip: under … FOMO traders | 443 | -20% | -38% | +4745% | -64% | -62% | -84% |
| skip: top traders already selling | 383 | -28% | -41% | -48% | -70% | -67% | -85% |
| skip: coin is … min old | 262 | -8% | -14% | -21% | -31% | -10% | -45% |
| skip: market cap $… outside range | 190 | -4% | -1% | -0% | -2% | -11% | -6% |
| skip: liquidity only $… | 66 | -67% | -100% | -83% | -100% | -84% | -98% |
| skip: top traders only bought $… | 47 | -11% | -3% | -12% | -2% | -6% | -1% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +88% | -18% | -18% | -83% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
