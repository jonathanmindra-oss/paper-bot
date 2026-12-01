# Paper-trading scoreboard

Updated 2026-12-01 11:40 UTC. Fake money only.

**Problem: the memes bot failed on its last run (2026-12-01 11:40 UTC): HTTPError: HTTP Error 429: Too Many Requests. Last good run: 2026-12-01 11:35.**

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

**Alert scorecard** (1334 FOMO alerts logged, 22 bought; 179 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1188 | -30% | -41% | 21% | -24% | -30% |
| 6 hours | 1141 | -48% | -76% | 16% | -70% | -47% |
| 24 hours | 584 | -60% | -83% | 9% | -90% | -60% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 528 | -23% | -32% | 23% |
| 1 hour | Not trending | 657 | -35% | -51% | 20% |
| 1 hour | Graduated | 953 | -18% | -26% | 25% |
| 1 hour | Still bonding | 234 | -79% | -100% | 7% |
| 6 hours | Trending | 509 | -44% | -71% | 17% |
| 6 hours | Not trending | 628 | -51% | -80% | 15% |
| 6 hours | Graduated | 927 | -41% | -65% | 19% |
| 6 hours | Still bonding | 213 | -76% | -100% | 4% |
| 24 hours | Trending | 274 | -62% | -85% | 7% |
| 24 hours | Not trending | 306 | -59% | -81% | 11% |
| 24 hours | Graduated | 520 | -58% | -80% | 9% |
| 24 hours | Still bonding | 63 | -79% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 309 | -15% | -33% | 18% |
| 1 hour | Not copycat | 879 | -35% | -44% | 22% |
| 6 hours | Copycat | 306 | -42% | -77% | 16% |
| 6 hours | Not copycat | 835 | -50% | -75% | 16% |
| 24 hours | Copycat | 139 | -55% | -81% | 9% |
| 24 hours | Not copycat | 445 | -62% | -84% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 548 | -29% | -34% | -50% | -76% | -63% | -81% |
| skip: top traders already selling | 312 | -41% | -51% | -65% | -76% | -82% | -88% |
| skip: only … top traders still holding | 268 | -21% | -77% | -25% | -86% | -46% | -88% |
| skip: coin is … min old | 116 | -14% | -9% | -31% | -25% | -40% | -51% |
| skip: liquidity only $… | 86 | -79% | -100% | -89% | -100% | -87% | -100% |
| skip: no DEX Screener price yet | 48 | - | - | - | - | - | - |
| skip: top traders only bought $… | 41 | -34% | -17% | -41% | -97% | -13% | -0% |
| skip: market cap $… outside range | 38 | +3% | +0% | -30% | -1% | +32% | -6% |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -83% | -83% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | - | - |
| skip: bet $… is under the $… minimum buy | 4 | -13% | -26% | +14% | +14% | - | - |
| skip: already up …% since the alert | 1 | -91% | -91% | -87% | -87% | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | -50% | -50% | - | - |

## Coinbase trend rules

- Not started yet.
