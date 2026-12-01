# Paper-trading scoreboard

Updated 2026-12-01 19:15 UTC. Fake money only.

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

**Alert scorecard** (1616 FOMO alerts logged, 22 bought; 228 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1419 | -30% | -40% | 22% | -24% | -30% |
| 6 hours | 1229 | -49% | -77% | 16% | -70% | -49% |
| 24 hours | 825 | -53% | -85% | 12% | -91% | -53% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 634 | -23% | -29% | 24% |
| 1 hour | Not trending | 782 | -36% | -51% | 20% |
| 1 hour | Graduated | 1133 | -19% | -25% | 25% |
| 1 hour | Still bonding | 285 | -77% | -100% | 7% |
| 6 hours | Trending | 537 | -45% | -71% | 17% |
| 6 hours | Not trending | 688 | -53% | -82% | 15% |
| 6 hours | Graduated | 974 | -42% | -65% | 19% |
| 6 hours | Still bonding | 254 | -78% | -100% | 4% |
| 24 hours | Trending | 366 | -45% | -84% | 14% |
| 24 hours | Not trending | 455 | -60% | -86% | 11% |
| 24 hours | Graduated | 703 | -49% | -81% | 13% |
| 24 hours | Still bonding | 121 | -74% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 376 | -16% | -33% | 22% |
| 1 hour | Not copycat | 1043 | -36% | -45% | 22% |
| 6 hours | Copycat | 314 | -42% | -77% | 16% |
| 6 hours | Not copycat | 915 | -52% | -76% | 16% |
| 24 hours | Copycat | 221 | -53% | -85% | 12% |
| 24 hours | Not copycat | 604 | -53% | -85% | 12% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 597 | -30% | -36% | -51% | -76% | -53% | -83% |
| skip: top traders already selling | 379 | -42% | -55% | -65% | -76% | -63% | -88% |
| skip: only … top traders still holding | 344 | -29% | -71% | -35% | -87% | -34% | -87% |
| skip: coin is … min old | 155 | -9% | -7% | -31% | -25% | -41% | -49% |
| skip: liquidity only $… | 106 | -70% | -100% | -86% | -100% | -80% | -100% |
| skip: market cap $… outside range | 87 | +0% | +0% | -28% | -0% | -33% | -56% |
| skip: no DEX Screener price yet | 58 | - | - | - | - | - | - |
| skip: top traders only bought $… | 47 | -31% | -10% | -37% | -94% | -59% | -100% |
| skip: bet $… is under the $… minimum buy | 16 | -34% | -54% | -56% | -72% | - | - |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -83% | -83% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | - | - |
| skip: big-name copycat (…) | 3 | -39% | -41% | -50% | -50% | - | - |
| skip: already up …% since the alert | 2 | -56% | -56% | -87% | -87% | - | - |

## Coinbase trend rules

- Not started yet.
