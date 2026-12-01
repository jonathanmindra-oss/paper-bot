# Paper-trading scoreboard

Updated 2026-12-01 01:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.69 (-28.6%) = cash $35.69 + open coins $0.00 (started $50.00)
- Closed trades: 19 | wins 4 | open 0
- Profit: -$14.31 | average win +$4.58 | average loss -$2.17
- Profit without the single best trade: -$20.05
- How trades ended: stop loss 15, take profit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 19:55 | Arrow | -$1.87 | stop loss (-84%) |
| 11-30 20:35 | Winston | +$3.70 | take profit (+182%) |
| 11-30 21:05 | DOG | -$0.96 | stop loss (-40%) |
| 11-30 21:25 | Winston | -$1.06 | stop loss (-45%) |
| 11-30 21:25 | geeg | +$5.74 | take profit (+261%) |
| 11-30 21:20 | PQCWALLET | -$1.25 | stop loss (-55%) |
| 12-01 00:10 | 🟢 | -$1.14 | stop loss (-45%) |
| 11-30 23:25 | XORA | -$2.00 | stop loss (-81%) |
| 11-30 23:05 | MOG | -$1.17 | stop loss (-46%) |
| 11-30 23:35 | Uribo | -$1.15 | stop loss (-49%) |

**Alert scorecard** (1167 FOMO alerts logged, 19 bought; 118 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1008 | -29% | -41% | 21% | -20% | -29% |
| 6 hours | 816 | -44% | -78% | 19% | -74% | -44% |
| 24 hours | 341 | -53% | -79% | 11% | -95% | -53% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 466 | -25% | -34% | 21% |
| 1 hour | Not trending | 539 | -33% | -49% | 21% |
| 1 hour | Graduated | 825 | -18% | -27% | 24% |
| 1 hour | Still bonding | 182 | -78% | -100% | 7% |
| 6 hours | Trending | 361 | -37% | -71% | 21% |
| 6 hours | Not trending | 451 | -50% | -83% | 17% |
| 6 hours | Graduated | 694 | -38% | -69% | 21% |
| 6 hours | Still bonding | 121 | -79% | -100% | 4% |
| 24 hours | Trending | 149 | -55% | -83% | 8% |
| 24 hours | Not trending | 188 | -51% | -78% | 13% |
| 24 hours | Graduated | 307 | -50% | -77% | 11% |
| 24 hours | Still bonding | 33 | -78% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 276 | -9% | -31% | 20% |
| 1 hour | Not copycat | 732 | -37% | -47% | 22% |
| 6 hours | Copycat | 217 | -33% | -78% | 19% |
| 6 hours | Not copycat | 599 | -48% | -77% | 19% |
| 24 hours | Copycat | 95 | -43% | -79% | 11% |
| 24 hours | Not copycat | 246 | -57% | -79% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 487 | -28% | -34% | -46% | -72% | -58% | -81% |
| skip: top traders already selling | 275 | -49% | -59% | -65% | -81% | -78% | -85% |
| skip: only … top traders still holding | 196 | -10% | -73% | -11% | -84% | -20% | -82% |
| skip: coin is … min old | 100 | -14% | -7% | -30% | -25% | -38% | -49% |
| skip: liquidity only $… | 70 | -78% | -100% | -85% | -100% | -82% | -100% |
| skip: no DEX Screener price yet | 45 | - | - | - | - | - | - |
| skip: top traders only bought $… | 38 | -32% | -17% | -40% | -100% | -6% | -5% |
| skip: market cap $… outside range | 31 | +7% | +2% | -38% | -31% | +49% | +11% |
| skip: already holding it | 10 | -11% | -48% | -18% | -18% | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 5 | -43% | -43% | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
