# Paper-trading scoreboard

Updated 2026-12-02 22:35 UTC. Fake money only.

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

**Alert scorecard** (2736 FOMO alerts logged, 22 bought; 437 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2372 | -28% | -35% | 24% | -24% | -28% |
| 6 hours | 2138 | -42% | -69% | 17% | -70% | -42% |
| 24 hours | 1632 | -52% | -83% | 12% | -69% | -52% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 6 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1099 | -19% | -25% | 27% |
| 1 hour | Not trending | 1269 | -35% | -50% | 21% |
| 1 hour | Graduated | 1895 | -17% | -21% | 28% |
| 1 hour | Still bonding | 475 | -71% | -100% | 8% |
| 6 hours | Trending | 966 | -33% | -62% | 19% |
| 6 hours | Not trending | 1167 | -50% | -75% | 16% |
| 6 hours | Graduated | 1717 | -33% | -56% | 20% |
| 6 hours | Still bonding | 419 | -76% | -100% | 5% |
| 24 hours | Trending | 737 | -47% | -78% | 15% |
| 24 hours | Not trending | 891 | -57% | -85% | 11% |
| 24 hours | Graduated | 1318 | -48% | -74% | 14% |
| 24 hours | Still bonding | 313 | -72% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 698 | -16% | -26% | 26% |
| 1 hour | Not copycat | 1674 | -32% | -42% | 23% |
| 6 hours | Copycat | 601 | -27% | -67% | 21% |
| 6 hours | Not copycat | 1537 | -48% | -70% | 16% |
| 24 hours | Copycat | 437 | -47% | -82% | 14% |
| 24 hours | Not copycat | 1195 | -54% | -84% | 12% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 806 | -30% | -40% | -41% | -78% | -59% | -86% |
| skip: top traders already selling | 708 | -37% | -55% | -50% | -78% | -64% | -87% |
| skip: only … top traders still holding | 679 | -29% | -64% | -44% | -82% | -57% | -90% |
| skip: coin is … min old | 293 | -9% | -8% | -19% | -20% | -38% | -48% |
| skip: market cap $… outside range | 239 | -5% | -1% | -16% | -5% | -7% | -5% |
| skip: liquidity only $… | 157 | -64% | -100% | -73% | -100% | -60% | -100% |
| skip: no DEX Screener price yet | 94 | - | - | - | - | - | - |
| skip: top traders only bought $… | 75 | -31% | -10% | -27% | -19% | -47% | -56% |
| skip: bet $… is under the $… minimum buy | 63 | -12% | -52% | -21% | -82% | -65% | -66% |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -71% | -88% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: big-name copycat (…) | 6 | -17% | -22% | -43% | -40% | -87% | -95% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | -53% | -56% |
| skip: already up …% since the alert | 3 | -65% | -82% | -85% | -85% | -87% | -87% |

## Coinbase trend rules

- Not started yet.
