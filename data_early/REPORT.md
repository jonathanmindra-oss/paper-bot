# Paper-trading scoreboard

Updated 2026-12-02 15:40 UTC. Fake money only.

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

**Alert scorecard** (2353 FOMO alerts logged, 22 bought; 381 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2058 | -27% | -34% | 23% | -24% | -27% |
| 6 hours | 1924 | -42% | -71% | 17% | -70% | -42% |
| 24 hours | 1341 | -57% | -86% | 10% | -69% | -57% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 6 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 945 | -18% | -25% | 26% |
| 1 hour | Not trending | 1109 | -35% | -48% | 20% |
| 1 hour | Graduated | 1658 | -17% | -21% | 26% |
| 1 hour | Still bonding | 398 | -71% | -100% | 8% |
| 6 hours | Trending | 879 | -32% | -65% | 19% |
| 6 hours | Not trending | 1040 | -51% | -76% | 15% |
| 6 hours | Graduated | 1546 | -34% | -58% | 20% |
| 6 hours | Still bonding | 376 | -76% | -100% | 5% |
| 24 hours | Trending | 596 | -52% | -85% | 12% |
| 24 hours | Not trending | 741 | -61% | -87% | 9% |
| 24 hours | Graduated | 1074 | -53% | -80% | 11% |
| 24 hours | Still bonding | 266 | -75% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 568 | -18% | -28% | 23% |
| 1 hour | Not copycat | 1490 | -31% | -40% | 23% |
| 6 hours | Copycat | 531 | -29% | -72% | 19% |
| 6 hours | Not copycat | 1393 | -48% | -71% | 16% |
| 24 hours | Copycat | 350 | -52% | -85% | 11% |
| 24 hours | Not copycat | 991 | -59% | -87% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 750 | -30% | -40% | -40% | -77% | -57% | -86% |
| skip: top traders already selling | 598 | -37% | -51% | -49% | -78% | -69% | -88% |
| skip: only … top traders still holding | 580 | -26% | -64% | -42% | -84% | -55% | -91% |
| skip: coin is … min old | 218 | -9% | -8% | -27% | -25% | -43% | -55% |
| skip: market cap $… outside range | 196 | -5% | -1% | -16% | -2% | -17% | -6% |
| skip: liquidity only $… | 136 | -67% | -100% | -71% | -100% | -69% | -100% |
| skip: no DEX Screener price yet | 86 | - | - | - | - | - | - |
| skip: top traders only bought $… | 62 | -26% | -3% | -34% | -36% | -53% | -78% |
| skip: bet $… is under the $… minimum buy | 50 | -21% | -51% | -17% | -81% | -68% | -62% |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -71% | -88% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: big-name copycat (…) | 6 | -17% | -22% | -43% | -40% | -72% | -72% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | -53% | -56% |
| skip: already up …% since the alert | 2 | -56% | -56% | -85% | -85% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
