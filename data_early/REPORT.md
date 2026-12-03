# Paper-trading scoreboard

Updated 2026-12-03 02:50 UTC. Fake money only.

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

**Alert scorecard** (2987 FOMO alerts logged, 22 bought; 470 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2620 | -27% | -35% | 24% | -24% | -27% |
| 6 hours | 2317 | -42% | -69% | 18% | -70% | -42% |
| 24 hours | 1788 | -51% | -83% | 13% | -69% | -51% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 6 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1245 | -19% | -25% | 27% |
| 1 hour | Not trending | 1371 | -34% | -48% | 21% |
| 1 hour | Graduated | 2116 | -16% | -21% | 28% |
| 1 hour | Still bonding | 502 | -72% | -100% | 8% |
| 6 hours | Trending | 1065 | -33% | -60% | 20% |
| 6 hours | Not trending | 1247 | -50% | -75% | 16% |
| 6 hours | Graduated | 1849 | -33% | -54% | 21% |
| 6 hours | Still bonding | 466 | -77% | -100% | 5% |
| 24 hours | Trending | 824 | -45% | -81% | 15% |
| 24 hours | Not trending | 960 | -56% | -85% | 11% |
| 24 hours | Graduated | 1449 | -47% | -74% | 14% |
| 24 hours | Still bonding | 338 | -73% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 815 | -18% | -26% | 26% |
| 1 hour | Not copycat | 1805 | -31% | -42% | 23% |
| 6 hours | Copycat | 668 | -27% | -65% | 22% |
| 6 hours | Not copycat | 1649 | -48% | -71% | 16% |
| 24 hours | Copycat | 508 | -44% | -82% | 16% |
| 24 hours | Not copycat | 1280 | -55% | -84% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 839 | -30% | -40% | -42% | -78% | -53% | -85% |
| skip: top traders already selling | 790 | -35% | -54% | -51% | -80% | -62% | -88% |
| skip: only … top traders still holding | 720 | -29% | -63% | -44% | -82% | -58% | -90% |
| skip: coin is … min old | 354 | -10% | -8% | -20% | -21% | -37% | -47% |
| skip: market cap $… outside range | 257 | -5% | -1% | -13% | -2% | -6% | -5% |
| skip: liquidity only $… | 166 | -66% | -100% | -72% | -100% | -59% | -100% |
| skip: no DEX Screener price yet | 109 | - | - | - | - | - | - |
| skip: top traders only bought $… | 84 | -31% | -10% | -34% | -34% | -36% | -47% |
| skip: bet $… is under the $… minimum buy | 78 | -14% | -50% | -25% | -82% | -45% | -68% |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -71% | -88% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: big-name copycat (…) | 7 | -17% | -22% | -43% | -40% | -87% | -95% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | -53% | -56% |
| skip: already up …% since the alert | 3 | -65% | -82% | -85% | -85% | -87% | -87% |

## Coinbase trend rules

- Not started yet.
