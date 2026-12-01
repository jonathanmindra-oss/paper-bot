# Paper-trading scoreboard

Updated 2026-12-01 04:05 UTC. Fake money only.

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

**Alert scorecard** (1227 FOMO alerts logged, 22 bought; 144 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1094 | -30% | -40% | 21% | -24% | -30% |
| 6 hours | 923 | -47% | -78% | 17% | -71% | -46% |
| 24 hours | 452 | -59% | -82% | 10% | -95% | -59% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 498 | -23% | -33% | 22% |
| 1 hour | Not trending | 593 | -35% | -51% | 20% |
| 1 hour | Graduated | 897 | -19% | -27% | 24% |
| 1 hour | Still bonding | 196 | -78% | -100% | 8% |
| 6 hours | Trending | 416 | -41% | -73% | 19% |
| 6 hours | Not trending | 503 | -51% | -82% | 16% |
| 6 hours | Graduated | 765 | -40% | -69% | 20% |
| 6 hours | Still bonding | 157 | -83% | -100% | 3% |
| 24 hours | Trending | 207 | -62% | -87% | 8% |
| 24 hours | Not trending | 241 | -56% | -79% | 11% |
| 24 hours | Graduated | 408 | -58% | -81% | 9% |
| 24 hours | Still bonding | 43 | -72% | -100% | 12% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 299 | -13% | -33% | 19% |
| 1 hour | Not copycat | 795 | -36% | -45% | 22% |
| 6 hours | Copycat | 263 | -40% | -80% | 16% |
| 6 hours | Not copycat | 660 | -49% | -76% | 18% |
| 24 hours | Copycat | 122 | -53% | -81% | 8% |
| 24 hours | Not copycat | 330 | -61% | -84% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 513 | -28% | -34% | -47% | -73% | -67% | -84% |
| skip: top traders already selling | 288 | -45% | -55% | -67% | -81% | -80% | -87% |
| skip: only … top traders still holding | 220 | -17% | -75% | -19% | -85% | -26% | -81% |
| skip: coin is … min old | 107 | -14% | -9% | -33% | -27% | -41% | -53% |
| skip: liquidity only $… | 72 | -76% | -100% | -87% | -100% | -84% | -100% |
| skip: no DEX Screener price yet | 47 | - | - | - | - | - | - |
| skip: top traders only bought $… | 40 | -34% | -19% | -41% | -97% | -5% | +0% |
| skip: market cap $… outside range | 32 | +4% | +1% | -36% | -31% | +32% | -6% |
| skip: already holding it | 15 | -16% | -38% | -45% | -88% | -95% | -95% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 5 | -43% | -43% | -84% | -84% | - | - |
| skip: already up …% since the alert | 1 | -91% | -91% | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | -50% | -50% | - | - |

## Coinbase trend rules

- Not started yet.
