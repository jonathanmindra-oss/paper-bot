# Paper-trading scoreboard

Updated 2026-12-01 21:15 UTC. Fake money only.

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

**Alert scorecard** (1714 FOMO alerts logged, 22 bought; 246 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1497 | -30% | -38% | 22% | -24% | -30% |
| 6 hours | 1308 | -49% | -76% | 16% | -70% | -49% |
| 24 hours | 898 | -55% | -86% | 11% | -67% | -54% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 677 | -23% | -27% | 24% |
| 1 hour | Not trending | 817 | -36% | -51% | 20% |
| 1 hour | Graduated | 1198 | -19% | -24% | 25% |
| 1 hour | Still bonding | 298 | -77% | -100% | 7% |
| 6 hours | Trending | 575 | -45% | -70% | 18% |
| 6 hours | Not trending | 729 | -53% | -81% | 15% |
| 6 hours | Graduated | 1042 | -42% | -65% | 19% |
| 6 hours | Still bonding | 265 | -79% | -100% | 4% |
| 24 hours | Trending | 407 | -48% | -85% | 13% |
| 24 hours | Not trending | 487 | -60% | -86% | 11% |
| 24 hours | Graduated | 749 | -50% | -81% | 13% |
| 24 hours | Still bonding | 148 | -78% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 402 | -17% | -31% | 21% |
| 1 hour | Not copycat | 1095 | -35% | -42% | 22% |
| 6 hours | Copycat | 334 | -40% | -76% | 17% |
| 6 hours | Not copycat | 974 | -52% | -76% | 15% |
| 24 hours | Copycat | 257 | -56% | -87% | 12% |
| 24 hours | Not copycat | 641 | -54% | -85% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 615 | -30% | -36% | -51% | -76% | -53% | -83% |
| skip: top traders already selling | 400 | -42% | -55% | -64% | -77% | -67% | -88% |
| skip: only … top traders still holding | 355 | -31% | -71% | -38% | -86% | -38% | -88% |
| skip: coin is … min old | 171 | -9% | -8% | -31% | -26% | -40% | -53% |
| skip: market cap $… outside range | 120 | -0% | +0% | -23% | +1% | -28% | -53% |
| skip: liquidity only $… | 113 | -70% | -100% | -87% | -100% | -83% | -100% |
| skip: no DEX Screener price yet | 61 | - | - | - | - | - | - |
| skip: top traders only bought $… | 50 | -29% | -9% | -37% | -94% | -59% | -100% |
| skip: bet $… is under the $… minimum buy | 20 | -41% | -58% | -44% | -72% | - | - |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -85% | -88% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | - | - |
| skip: big-name copycat (…) | 3 | -39% | -41% | -50% | -50% | -72% | -72% |
| skip: already up …% since the alert | 2 | -56% | -56% | -87% | -87% | - | - |

## Coinbase trend rules

- Not started yet.
