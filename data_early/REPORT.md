# Paper-trading scoreboard

Updated 2026-12-01 21:20 UTC. Fake money only.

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

**Alert scorecard** (1716 FOMO alerts logged, 22 bought; 247 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1506 | -30% | -38% | 22% | -24% | -30% |
| 6 hours | 1313 | -49% | -76% | 16% | -70% | -49% |
| 24 hours | 905 | -54% | -86% | 12% | -67% | -54% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 680 | -23% | -27% | 24% |
| 1 hour | Not trending | 823 | -36% | -51% | 20% |
| 1 hour | Graduated | 1205 | -19% | -24% | 25% |
| 1 hour | Still bonding | 300 | -77% | -100% | 7% |
| 6 hours | Trending | 576 | -44% | -70% | 18% |
| 6 hours | Not trending | 733 | -53% | -80% | 15% |
| 6 hours | Graduated | 1046 | -42% | -64% | 19% |
| 6 hours | Still bonding | 266 | -79% | -100% | 4% |
| 24 hours | Trending | 410 | -47% | -85% | 13% |
| 24 hours | Not trending | 491 | -60% | -86% | 11% |
| 24 hours | Graduated | 755 | -50% | -81% | 13% |
| 24 hours | Still bonding | 149 | -78% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 403 | -17% | -31% | 21% |
| 1 hour | Not copycat | 1103 | -35% | -42% | 22% |
| 6 hours | Copycat | 336 | -40% | -76% | 18% |
| 6 hours | Not copycat | 977 | -52% | -75% | 15% |
| 24 hours | Copycat | 259 | -56% | -87% | 12% |
| 24 hours | Not copycat | 646 | -54% | -85% | 12% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 616 | -30% | -36% | -51% | -76% | -52% | -83% |
| skip: top traders already selling | 400 | -43% | -55% | -64% | -76% | -67% | -88% |
| skip: only … top traders still holding | 356 | -31% | -71% | -38% | -86% | -38% | -88% |
| skip: coin is … min old | 171 | -9% | -8% | -31% | -26% | -40% | -53% |
| skip: market cap $… outside range | 120 | -0% | +0% | -23% | +1% | -28% | -53% |
| skip: liquidity only $… | 113 | -70% | -100% | -87% | -100% | -83% | -100% |
| skip: no DEX Screener price yet | 61 | - | - | - | - | - | - |
| skip: top traders only bought $… | 50 | -29% | -9% | -37% | -94% | -59% | -100% |
| skip: bet $… is under the $… minimum buy | 21 | -41% | -58% | -44% | -72% | - | - |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -48% | -88% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | - | - |
| skip: big-name copycat (…) | 3 | -39% | -41% | -50% | -50% | -72% | -72% |
| skip: already up …% since the alert | 2 | -56% | -56% | -87% | -87% | - | - |

## Coinbase trend rules

- Not started yet.
