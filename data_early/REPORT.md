# Paper-trading scoreboard

Updated 2026-12-03 00:10 UTC. Fake money only.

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

**Alert scorecard** (2862 FOMO alerts logged, 22 bought; 456 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2483 | -28% | -36% | 23% | -24% | -28% |
| 6 hours | 2187 | -42% | -69% | 17% | -70% | -41% |
| 24 hours | 1709 | -52% | -83% | 12% | -69% | -52% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 6 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1161 | -20% | -26% | 26% |
| 1 hour | Not trending | 1318 | -35% | -50% | 21% |
| 1 hour | Graduated | 1991 | -17% | -21% | 27% |
| 1 hour | Still bonding | 490 | -72% | -100% | 8% |
| 6 hours | Trending | 991 | -32% | -62% | 19% |
| 6 hours | Not trending | 1191 | -50% | -74% | 16% |
| 6 hours | Graduated | 1756 | -33% | -55% | 20% |
| 6 hours | Still bonding | 429 | -76% | -100% | 5% |
| 24 hours | Trending | 781 | -47% | -81% | 14% |
| 24 hours | Not trending | 924 | -57% | -85% | 11% |
| 24 hours | Graduated | 1390 | -48% | -75% | 14% |
| 24 hours | Still bonding | 318 | -73% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 760 | -18% | -27% | 26% |
| 1 hour | Not copycat | 1723 | -33% | -42% | 22% |
| 6 hours | Copycat | 615 | -26% | -66% | 21% |
| 6 hours | Not copycat | 1572 | -47% | -70% | 16% |
| 24 hours | Copycat | 479 | -46% | -83% | 14% |
| 24 hours | Not copycat | 1230 | -55% | -84% | 12% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 825 | -30% | -40% | -42% | -78% | -53% | -86% |
| skip: top traders already selling | 755 | -38% | -55% | -48% | -77% | -65% | -88% |
| skip: only … top traders still holding | 703 | -30% | -64% | -45% | -82% | -58% | -90% |
| skip: coin is … min old | 320 | -11% | -9% | -18% | -20% | -38% | -48% |
| skip: market cap $… outside range | 244 | -5% | -1% | -15% | -5% | -5% | -4% |
| skip: liquidity only $… | 161 | -64% | -100% | -70% | -100% | -60% | -100% |
| skip: no DEX Screener price yet | 102 | - | - | - | - | - | - |
| skip: top traders only bought $… | 79 | -31% | -10% | -33% | -34% | -38% | -52% |
| skip: bet $… is under the $… minimum buy | 70 | -13% | -52% | -24% | -82% | -40% | -67% |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -71% | -88% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: big-name copycat (…) | 6 | -17% | -22% | -43% | -40% | -87% | -95% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | -53% | -56% |
| skip: already up …% since the alert | 3 | -65% | -82% | -85% | -85% | -87% | -87% |

## Coinbase trend rules

- Not started yet.
