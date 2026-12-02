# Paper-trading scoreboard

Updated 2026-12-02 19:40 UTC. Fake money only.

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

**Alert scorecard** (2518 FOMO alerts logged, 22 bought; 412 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2194 | -27% | -34% | 23% | -24% | -27% |
| 6 hours | 2039 | -42% | -70% | 17% | -70% | -42% |
| 24 hours | 1493 | -55% | -85% | 11% | -69% | -55% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 6 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1000 | -18% | -25% | 26% |
| 1 hour | Not trending | 1190 | -35% | -48% | 21% |
| 1 hour | Graduated | 1764 | -17% | -21% | 27% |
| 1 hour | Still bonding | 428 | -71% | -100% | 8% |
| 6 hours | Trending | 929 | -32% | -62% | 19% |
| 6 hours | Not trending | 1105 | -51% | -76% | 15% |
| 6 hours | Graduated | 1638 | -34% | -56% | 20% |
| 6 hours | Still bonding | 399 | -77% | -100% | 5% |
| 24 hours | Trending | 665 | -50% | -84% | 13% |
| 24 hours | Not trending | 824 | -59% | -87% | 10% |
| 24 hours | Graduated | 1195 | -51% | -78% | 12% |
| 24 hours | Still bonding | 297 | -71% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 620 | -18% | -27% | 25% |
| 1 hour | Not copycat | 1574 | -31% | -40% | 23% |
| 6 hours | Copycat | 559 | -27% | -69% | 20% |
| 6 hours | Not copycat | 1480 | -48% | -70% | 16% |
| 24 hours | Copycat | 398 | -51% | -84% | 12% |
| 24 hours | Not copycat | 1095 | -56% | -86% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 781 | -31% | -40% | -40% | -77% | -58% | -85% |
| skip: only … top traders still holding | 636 | -28% | -64% | -43% | -83% | -56% | -90% |
| skip: top traders already selling | 635 | -37% | -52% | -50% | -78% | -70% | -88% |
| skip: coin is … min old | 245 | -7% | -7% | -21% | -22% | -39% | -51% |
| skip: market cap $… outside range | 216 | -5% | -1% | -17% | -6% | -12% | -6% |
| skip: liquidity only $… | 145 | -64% | -100% | -72% | -100% | -57% | -100% |
| skip: no DEX Screener price yet | 88 | - | - | - | - | - | - |
| skip: top traders only bought $… | 72 | -30% | -10% | -30% | -29% | -49% | -59% |
| skip: bet $… is under the $… minimum buy | 54 | -24% | -52% | -17% | -81% | -62% | -62% |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -71% | -88% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: big-name copycat (…) | 6 | -17% | -22% | -43% | -40% | -87% | -95% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | -53% | -56% |
| skip: already up …% since the alert | 2 | -56% | -56% | -85% | -85% | -87% | -87% |

## Coinbase trend rules

- Not started yet.
