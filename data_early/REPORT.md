# Paper-trading scoreboard

Updated 2026-12-01 06:30 UTC. Fake money only.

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

**Alert scorecard** (1266 FOMO alerts logged, 22 bought; 158 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1125 | -30% | -41% | 21% | -24% | -30% |
| 6 hours | 1030 | -47% | -77% | 16% | -70% | -47% |
| 24 hours | 520 | -61% | -83% | 9% | -90% | -61% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 507 | -23% | -33% | 22% |
| 1 hour | Not trending | 615 | -36% | -51% | 20% |
| 1 hour | Graduated | 916 | -19% | -27% | 24% |
| 1 hour | Still bonding | 208 | -79% | -100% | 7% |
| 6 hours | Trending | 468 | -44% | -73% | 18% |
| 6 hours | Not trending | 558 | -50% | -81% | 15% |
| 6 hours | Graduated | 843 | -41% | -65% | 19% |
| 6 hours | Still bonding | 186 | -78% | -100% | 4% |
| 24 hours | Trending | 240 | -62% | -85% | 8% |
| 24 hours | Not trending | 276 | -60% | -80% | 10% |
| 24 hours | Graduated | 464 | -59% | -81% | 9% |
| 24 hours | Still bonding | 55 | -76% | -100% | 11% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 302 | -13% | -33% | 19% |
| 1 hour | Not copycat | 823 | -36% | -45% | 21% |
| 6 hours | Copycat | 283 | -40% | -78% | 16% |
| 6 hours | Not copycat | 747 | -50% | -76% | 16% |
| 24 hours | Copycat | 133 | -56% | -81% | 8% |
| 24 hours | Not copycat | 387 | -63% | -84% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 527 | -29% | -34% | -48% | -73% | -65% | -83% |
| skip: top traders already selling | 303 | -44% | -53% | -67% | -79% | -81% | -87% |
| skip: only … top traders still holding | 237 | -21% | -78% | -17% | -85% | -44% | -87% |
| skip: coin is … min old | 110 | -15% | -9% | -31% | -24% | -41% | -53% |
| skip: liquidity only $… | 74 | -77% | -100% | -89% | -100% | -87% | -100% |
| skip: no DEX Screener price yet | 47 | - | - | - | - | - | - |
| skip: top traders only bought $… | 40 | -34% | -17% | -41% | -97% | -4% | +4% |
| skip: market cap $… outside range | 33 | +4% | +0% | -35% | -16% | +32% | -6% |
| skip: already holding it | 15 | -16% | -38% | -51% | -59% | -83% | -83% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | - | - |
| skip: already up …% since the alert | 1 | -91% | -91% | - | - | - | - |
| skip: bet $… is under the $… minimum buy | 1 | +78% | +78% | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | -50% | -50% | - | - |

## Coinbase trend rules

- Not started yet.
