# Paper-trading scoreboard

Updated 2026-11-30 23:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $36.78 (-26.4%) = cash $34.36 + open coins $2.42 (started $50.00)
- Closed trades: 18 | wins 4 | open 1
- Profit: -$13.17 | average win +$4.58 | average loss -$2.25
- Profit without the single best trade: -$18.91
- How trades ended: stop loss 14, take profit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 🟢 | 11-30 22:40 | $2.47 | -1% |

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

**Alert scorecard** (1104 FOMO alerts logged, 19 bought; 107 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 940 | -28% | -40% | 21% | -16% | -29% |
| 6 hours | 768 | -43% | -77% | 19% | -74% | -42% |
| 24 hours | 289 | -52% | -80% | 12% | -97% | -51% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 434 | -24% | -34% | 21% |
| 1 hour | Not trending | 503 | -33% | -48% | 21% |
| 1 hour | Graduated | 770 | -17% | -27% | 25% |
| 1 hour | Still bonding | 169 | -79% | -100% | 6% |
| 6 hours | Trending | 346 | -36% | -70% | 21% |
| 6 hours | Not trending | 418 | -49% | -83% | 17% |
| 6 hours | Graduated | 667 | -38% | -69% | 21% |
| 6 hours | Still bonding | 100 | -75% | -100% | 5% |
| 24 hours | Trending | 126 | -55% | -85% | 10% |
| 24 hours | Not trending | 159 | -49% | -79% | 15% |
| 24 hours | Graduated | 255 | -48% | -79% | 13% |
| 24 hours | Still bonding | 33 | -78% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 261 | -7% | -31% | 21% |
| 1 hour | Not copycat | 679 | -37% | -47% | 22% |
| 6 hours | Copycat | 201 | -32% | -80% | 18% |
| 6 hours | Not copycat | 567 | -47% | -75% | 19% |
| 24 hours | Copycat | 93 | -43% | -79% | 10% |
| 24 hours | Not copycat | 196 | -56% | -83% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 476 | -27% | -32% | -44% | -70% | -56% | -82% |
| skip: top traders already selling | 247 | -52% | -60% | -61% | -81% | -78% | -85% |
| skip: only … top traders still holding | 181 | -7% | -74% | -6% | -84% | -9% | -81% |
| skip: coin is … min old | 89 | -15% | -8% | -31% | -25% | -41% | -53% |
| skip: liquidity only $… | 68 | -80% | -100% | -84% | -100% | -82% | -100% |
| skip: no DEX Screener price yet | 42 | - | - | - | - | - | - |
| skip: top traders only bought $… | 38 | -31% | -17% | -42% | -100% | -9% | -8% |
| skip: market cap $… outside range | 28 | +7% | +2% | -38% | -29% | +49% | +11% |
| skip: already holding it | 10 | +37% | -15% | -18% | -18% | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 4 | -37% | -33% | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
