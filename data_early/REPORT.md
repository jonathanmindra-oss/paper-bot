# Paper-trading scoreboard

Updated 2026-12-01 00:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.99 (-28.0%) = cash $34.36 + open coins $1.63 (started $50.00)
- Closed trades: 18 | wins 4 | open 1
- Profit: -$13.17 | average win +$4.58 | average loss -$2.25
- Profit without the single best trade: -$18.91
- How trades ended: stop loss 14, take profit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 🟢 | 11-30 22:40 | $2.47 | -34% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 19:40 | coin | -$1.17 | stop loss (-50%) |
| 11-30 19:55 | Arrow | -$1.87 | stop loss (-84%) |
| 11-30 20:35 | Winston | +$3.70 | take profit (+182%) |
| 11-30 21:05 | DOG | -$0.96 | stop loss (-40%) |
| 11-30 21:25 | Winston | -$1.06 | stop loss (-45%) |
| 11-30 21:25 | geeg | +$5.74 | take profit (+261%) |
| 11-30 21:20 | PQCWALLET | -$1.25 | stop loss (-55%) |
| 11-30 23:25 | XORA | -$2.00 | stop loss (-81%) |
| 11-30 23:05 | MOG | -$1.17 | stop loss (-46%) |
| 11-30 23:35 | Uribo | -$1.15 | stop loss (-49%) |

**Alert scorecard** (1120 FOMO alerts logged, 19 bought; 116 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 957 | -28% | -40% | 22% | -19% | -28% |
| 6 hours | 785 | -43% | -77% | 19% | -74% | -43% |
| 24 hours | 305 | -52% | -80% | 12% | -97% | -51% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 442 | -24% | -34% | 21% |
| 1 hour | Not trending | 512 | -32% | -48% | 21% |
| 1 hour | Graduated | 784 | -18% | -27% | 24% |
| 1 hour | Still bonding | 172 | -76% | -100% | 8% |
| 6 hours | Trending | 351 | -37% | -71% | 21% |
| 6 hours | Not trending | 430 | -49% | -82% | 17% |
| 6 hours | Graduated | 677 | -38% | -69% | 21% |
| 6 hours | Still bonding | 107 | -77% | -100% | 5% |
| 24 hours | Trending | 135 | -55% | -85% | 9% |
| 24 hours | Not trending | 166 | -49% | -78% | 14% |
| 24 hours | Graduated | 271 | -49% | -78% | 13% |
| 24 hours | Still bonding | 33 | -78% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 265 | -8% | -32% | 20% |
| 1 hour | Not copycat | 692 | -36% | -45% | 22% |
| 6 hours | Copycat | 207 | -32% | -80% | 19% |
| 6 hours | Not copycat | 578 | -47% | -76% | 19% |
| 24 hours | Copycat | 94 | -44% | -79% | 10% |
| 24 hours | Not copycat | 211 | -55% | -82% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 485 | -27% | -32% | -44% | -70% | -57% | -82% |
| skip: top traders already selling | 253 | -50% | -59% | -62% | -81% | -78% | -85% |
| skip: only … top traders still holding | 184 | -7% | -73% | -8% | -84% | -12% | -81% |
| skip: coin is … min old | 93 | -15% | -8% | -31% | -25% | -38% | -49% |
| skip: liquidity only $… | 68 | -76% | -100% | -85% | -100% | -82% | -100% |
| skip: no DEX Screener price yet | 45 | - | - | - | - | - | - |
| skip: top traders only bought $… | 38 | -31% | -17% | -41% | -100% | -9% | -8% |
| skip: market cap $… outside range | 28 | +7% | +2% | -38% | -31% | +49% | +11% |
| skip: already holding it | 10 | +7% | -41% | -18% | -18% | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 4 | -37% | -33% | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
