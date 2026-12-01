# Paper-trading scoreboard

Updated 2026-12-01 20:15 UTC. Fake money only.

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

**Alert scorecard** (1659 FOMO alerts logged, 22 bought; 235 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1463 | -30% | -39% | 22% | -24% | -30% |
| 6 hours | 1264 | -50% | -76% | 16% | -70% | -49% |
| 24 hours | 850 | -53% | -85% | 12% | -92% | -53% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 659 | -23% | -28% | 24% |
| 1 hour | Not trending | 801 | -36% | -51% | 20% |
| 1 hour | Graduated | 1172 | -19% | -25% | 25% |
| 1 hour | Still bonding | 290 | -76% | -100% | 8% |
| 6 hours | Trending | 554 | -45% | -71% | 17% |
| 6 hours | Not trending | 706 | -53% | -81% | 15% |
| 6 hours | Graduated | 1001 | -42% | -65% | 19% |
| 6 hours | Still bonding | 262 | -79% | -100% | 4% |
| 24 hours | Trending | 376 | -46% | -84% | 13% |
| 24 hours | Not trending | 470 | -60% | -86% | 11% |
| 24 hours | Graduated | 717 | -49% | -81% | 13% |
| 24 hours | Still bonding | 132 | -76% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 388 | -16% | -32% | 21% |
| 1 hour | Not copycat | 1075 | -35% | -43% | 22% |
| 6 hours | Copycat | 326 | -42% | -77% | 16% |
| 6 hours | Not copycat | 938 | -52% | -76% | 15% |
| 24 hours | Copycat | 228 | -53% | -85% | 13% |
| 24 hours | Not copycat | 622 | -54% | -85% | 12% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 604 | -30% | -36% | -51% | -76% | -54% | -84% |
| skip: top traders already selling | 385 | -42% | -54% | -64% | -76% | -64% | -88% |
| skip: only … top traders still holding | 350 | -29% | -70% | -36% | -86% | -35% | -88% |
| skip: coin is … min old | 161 | -9% | -8% | -32% | -26% | -41% | -47% |
| skip: liquidity only $… | 113 | -69% | -100% | -86% | -100% | -82% | -100% |
| skip: market cap $… outside range | 102 | +0% | +0% | -27% | -1% | -27% | -46% |
| skip: no DEX Screener price yet | 58 | - | - | - | - | - | - |
| skip: top traders only bought $… | 48 | -30% | -10% | -37% | -94% | -59% | -100% |
| skip: bet $… is under the $… minimum buy | 18 | -34% | -54% | -60% | -68% | - | - |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -83% | -83% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | - | - |
| skip: big-name copycat (…) | 3 | -39% | -41% | -50% | -50% | -72% | -72% |
| skip: already up …% since the alert | 2 | -56% | -56% | -87% | -87% | - | - |

## Coinbase trend rules

- Not started yet.
