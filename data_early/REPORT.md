# Paper-trading scoreboard

Updated 2026-12-03 04:50 UTC. Fake money only.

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

**Alert scorecard** (3074 FOMO alerts logged, 22 bought; 490 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2704 | -28% | -36% | 24% | -24% | -28% |
| 6 hours | 2482 | -41% | -68% | 18% | -70% | -41% |
| 24 hours | 1842 | -52% | -83% | 13% | -69% | -52% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 6 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1291 | -20% | -26% | 26% |
| 1 hour | Not trending | 1409 | -34% | -48% | 21% |
| 1 hour | Graduated | 2189 | -17% | -21% | 28% |
| 1 hour | Still bonding | 513 | -73% | -100% | 8% |
| 6 hours | Trending | 1155 | -32% | -59% | 20% |
| 6 hours | Not trending | 1322 | -50% | -75% | 17% |
| 6 hours | Graduated | 1987 | -32% | -53% | 22% |
| 6 hours | Still bonding | 493 | -78% | -100% | 5% |
| 24 hours | Trending | 850 | -46% | -81% | 15% |
| 24 hours | Not trending | 988 | -57% | -85% | 11% |
| 24 hours | Graduated | 1493 | -47% | -75% | 14% |
| 24 hours | Still bonding | 348 | -72% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 854 | -19% | -27% | 26% |
| 1 hour | Not copycat | 1850 | -31% | -42% | 23% |
| 6 hours | Copycat | 752 | -25% | -64% | 24% |
| 6 hours | Not copycat | 1730 | -48% | -71% | 16% |
| 24 hours | Copycat | 524 | -44% | -82% | 16% |
| 24 hours | Not copycat | 1318 | -55% | -84% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 859 | -30% | -40% | -38% | -77% | -54% | -86% |
| skip: top traders already selling | 818 | -36% | -55% | -49% | -78% | -63% | -88% |
| skip: only … top traders still holding | 741 | -29% | -63% | -45% | -82% | -59% | -90% |
| skip: coin is … min old | 371 | -11% | -9% | -18% | -20% | -37% | -47% |
| skip: market cap $… outside range | 262 | -5% | -0% | -12% | -2% | -8% | -5% |
| skip: liquidity only $… | 173 | -67% | -100% | -72% | -100% | -58% | -100% |
| skip: no DEX Screener price yet | 110 | - | - | - | - | - | - |
| skip: bet $… is under the $… minimum buy | 85 | -18% | -50% | -31% | -77% | -48% | -71% |
| skip: top traders only bought $… | 85 | -31% | -10% | -34% | -36% | -35% | -41% |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -71% | -88% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: big-name copycat (…) | 7 | -27% | -25% | -43% | -40% | -85% | -84% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | -53% | -56% |
| skip: already up …% since the alert | 3 | -65% | -82% | -84% | -83% | -87% | -87% |

## Coinbase trend rules

- Not started yet.
