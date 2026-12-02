# Paper-trading scoreboard

Updated 2026-12-02 01:10 UTC. Fake money only.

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

**Alert scorecard** (1903 FOMO alerts logged, 22 bought; 269 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1692 | -30% | -37% | 22% | -24% | -30% |
| 6 hours | 1467 | -48% | -73% | 16% | -70% | -47% |
| 24 hours | 1068 | -55% | -85% | 11% | -65% | -55% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 781 | -23% | -27% | 24% |
| 1 hour | Not trending | 908 | -36% | -48% | 20% |
| 1 hour | Graduated | 1377 | -19% | -24% | 25% |
| 1 hour | Still bonding | 314 | -78% | -100% | 7% |
| 6 hours | Trending | 654 | -43% | -67% | 18% |
| 6 hours | Not trending | 809 | -51% | -78% | 14% |
| 6 hours | Graduated | 1172 | -41% | -61% | 19% |
| 6 hours | Still bonding | 294 | -75% | -100% | 5% |
| 24 hours | Trending | 487 | -50% | -85% | 12% |
| 24 hours | Not trending | 577 | -60% | -85% | 10% |
| 24 hours | Graduated | 880 | -51% | -80% | 12% |
| 24 hours | Still bonding | 187 | -76% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 472 | -18% | -33% | 21% |
| 1 hour | Not copycat | 1220 | -35% | -40% | 22% |
| 6 hours | Copycat | 389 | -40% | -75% | 18% |
| 6 hours | Not copycat | 1078 | -50% | -73% | 15% |
| 24 hours | Copycat | 292 | -56% | -85% | 11% |
| 24 hours | Not copycat | 776 | -55% | -85% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 638 | -28% | -37% | -52% | -76% | -54% | -84% |
| skip: top traders already selling | 488 | -40% | -50% | -64% | -76% | -66% | -87% |
| skip: only … top traders still holding | 396 | -32% | -69% | -40% | -86% | -39% | -88% |
| skip: coin is … min old | 177 | -10% | -9% | -28% | -22% | -42% | -53% |
| skip: market cap $… outside range | 145 | -3% | -0% | -19% | -5% | -24% | -12% |
| skip: liquidity only $… | 119 | -72% | -100% | -72% | -100% | -86% | -100% |
| skip: no DEX Screener price yet | 68 | - | - | - | - | - | - |
| skip: top traders only bought $… | 55 | -29% | -11% | -35% | -51% | -58% | -97% |
| skip: bet $… is under the $… minimum buy | 31 | -33% | -61% | -44% | -68% | - | - |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -59% | -75% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | -53% | -56% |
| skip: big-name copycat (…) | 3 | -39% | -41% | -69% | -78% | -72% | -72% |
| skip: already up …% since the alert | 2 | -56% | -56% | -85% | -85% | - | - |

## Coinbase trend rules

- Not started yet.
