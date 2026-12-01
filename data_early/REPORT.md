# Paper-trading scoreboard

Updated 2026-12-01 23:55 UTC. Fake money only.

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

**Alert scorecard** (1852 FOMO alerts logged, 22 bought; 266 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1616 | -30% | -36% | 22% | -24% | -30% |
| 6 hours | 1419 | -49% | -74% | 16% | -70% | -48% |
| 24 hours | 1017 | -54% | -85% | 11% | -65% | -54% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 737 | -23% | -27% | 24% |
| 1 hour | Not trending | 876 | -36% | -49% | 19% |
| 1 hour | Graduated | 1306 | -19% | -23% | 25% |
| 1 hour | Still bonding | 309 | -78% | -100% | 7% |
| 6 hours | Trending | 627 | -43% | -69% | 19% |
| 6 hours | Not trending | 788 | -53% | -78% | 14% |
| 6 hours | Graduated | 1135 | -41% | -62% | 19% |
| 6 hours | Still bonding | 283 | -79% | -100% | 4% |
| 24 hours | Trending | 463 | -48% | -85% | 13% |
| 24 hours | Not trending | 550 | -59% | -85% | 10% |
| 24 hours | Graduated | 832 | -50% | -80% | 13% |
| 24 hours | Still bonding | 184 | -76% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 429 | -17% | -31% | 21% |
| 1 hour | Not copycat | 1187 | -35% | -40% | 22% |
| 6 hours | Copycat | 375 | -40% | -75% | 19% |
| 6 hours | Not copycat | 1044 | -52% | -74% | 15% |
| 24 hours | Copycat | 281 | -56% | -85% | 11% |
| 24 hours | Not copycat | 736 | -54% | -85% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 635 | -31% | -37% | -51% | -77% | -54% | -83% |
| skip: top traders already selling | 460 | -40% | -50% | -64% | -76% | -65% | -87% |
| skip: only … top traders still holding | 385 | -32% | -71% | -40% | -86% | -36% | -88% |
| skip: coin is … min old | 174 | -9% | -8% | -27% | -22% | -41% | -57% |
| skip: market cap $… outside range | 144 | -3% | -1% | -20% | -1% | -26% | -45% |
| skip: liquidity only $… | 117 | -71% | -100% | -87% | -100% | -86% | -100% |
| skip: no DEX Screener price yet | 67 | - | - | - | - | - | - |
| skip: top traders only bought $… | 53 | -28% | -9% | -35% | -58% | -58% | -97% |
| skip: bet $… is under the $… minimum buy | 28 | -47% | -58% | -44% | -68% | - | - |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -59% | -75% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | -52% | -50% |
| skip: big-name copycat (…) | 3 | -39% | -41% | -69% | -78% | -72% | -72% |
| skip: already up …% since the alert | 2 | -56% | -56% | -85% | -85% | - | - |

## Coinbase trend rules

- Not started yet.
