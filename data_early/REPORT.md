# Paper-trading scoreboard

Updated 2026-12-01 10:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $32.51 (-35.0%) = cash $32.51 + open coins $0.00 (started $50.00)
- Closed trades: 22 | wins 4 | open 0
- Profit: -$17.49 | average win +$4.58 | average loss -$1.99
- Profit without the single best trade: -$23.23
- How trades ended: stop loss 18, take profit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 21:25 | Winston | -$1.06 | stop loss (-45%) |
| 11-30 21:25 | geeg | +$5.74 | take profit (+261%) |
| 11-30 21:20 | PQCWALLET | -$1.25 | stop loss (-55%) |
| 12-01 00:10 | 🟢 | -$1.14 | stop loss (-45%) |
| 11-30 23:25 | XORA | -$2.00 | stop loss (-81%) |
| 11-30 23:05 | MOG | -$1.17 | stop loss (-46%) |
| 11-30 23:35 | Uribo | -$1.15 | stop loss (-49%) |
| 12-01 02:40 | pork | -$0.95 | stop loss (-43%) |
| 12-01 03:40 | LMSM | -$0.97 | stop loss (-44%) |
| 12-01 02:25 | Hanami | -$1.26 | stop loss (-58%) |

**Alert scorecard** (1317 FOMO alerts logged, 22 bought; 175 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1176 | -29% | -40% | 21% | -24% | -29% |
| 6 hours | 1123 | -48% | -76% | 16% | -70% | -47% |
| 24 hours | 573 | -60% | -82% | 9% | -90% | -60% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 527 | -23% | -32% | 23% |
| 1 hour | Not trending | 646 | -35% | -50% | 20% |
| 1 hour | Graduated | 950 | -18% | -26% | 25% |
| 1 hour | Still bonding | 225 | -78% | -100% | 7% |
| 6 hours | Trending | 497 | -44% | -71% | 18% |
| 6 hours | Not trending | 622 | -51% | -80% | 15% |
| 6 hours | Graduated | 914 | -41% | -65% | 19% |
| 6 hours | Still bonding | 208 | -76% | -100% | 4% |
| 24 hours | Trending | 269 | -61% | -85% | 7% |
| 24 hours | Not trending | 300 | -59% | -80% | 11% |
| 24 hours | Graduated | 510 | -58% | -79% | 9% |
| 24 hours | Still bonding | 62 | -78% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 305 | -14% | -33% | 19% |
| 1 hour | Not copycat | 871 | -35% | -44% | 22% |
| 6 hours | Copycat | 306 | -42% | -77% | 16% |
| 6 hours | Not copycat | 817 | -50% | -75% | 16% |
| 24 hours | Copycat | 136 | -54% | -81% | 10% |
| 24 hours | Not copycat | 437 | -62% | -83% | 8% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 544 | -29% | -34% | -50% | -75% | -62% | -81% |
| skip: top traders already selling | 311 | -40% | -51% | -66% | -77% | -82% | -88% |
| skip: only … top traders still holding | 258 | -20% | -76% | -24% | -86% | -45% | -87% |
| skip: coin is … min old | 115 | -14% | -9% | -30% | -24% | -40% | -51% |
| skip: liquidity only $… | 82 | -77% | -100% | -88% | -100% | -87% | -100% |
| skip: no DEX Screener price yet | 48 | - | - | - | - | - | - |
| skip: top traders only bought $… | 40 | -34% | -17% | -41% | -97% | -13% | -0% |
| skip: market cap $… outside range | 38 | +3% | +0% | -30% | -1% | +32% | -6% |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -83% | -83% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | - | - |
| skip: bet $… is under the $… minimum buy | 4 | -13% | -26% | - | - | - | - |
| skip: already up …% since the alert | 1 | -91% | -91% | -87% | -87% | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | -50% | -50% | - | - |

## Coinbase trend rules

- Not started yet.
