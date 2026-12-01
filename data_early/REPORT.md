# Paper-trading scoreboard

Updated 2026-12-01 02:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $33.44 (-33.1%) = cash $30.15 + open coins $3.29 (started $50.00)
- Closed trades: 20 | wins 4 | open 2
- Profit: -$15.57 | average win +$4.58 | average loss -$2.12
- Profit without the single best trade: -$21.31
- How trades ended: stop loss 16, take profit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| pork | 12-01 01:45 | $2.14 | -40% |
| LMSM | 12-01 01:55 | $2.14 | -6% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 20:35 | Winston | +$3.70 | take profit (+182%) |
| 11-30 21:05 | DOG | -$0.96 | stop loss (-40%) |
| 11-30 21:25 | Winston | -$1.06 | stop loss (-45%) |
| 11-30 21:25 | geeg | +$5.74 | take profit (+261%) |
| 11-30 21:20 | PQCWALLET | -$1.25 | stop loss (-55%) |
| 12-01 00:10 | 🟢 | -$1.14 | stop loss (-45%) |
| 11-30 23:25 | XORA | -$2.00 | stop loss (-81%) |
| 11-30 23:05 | MOG | -$1.17 | stop loss (-46%) |
| 11-30 23:35 | Uribo | -$1.15 | stop loss (-49%) |
| 12-01 02:25 | Hanami | -$1.26 | stop loss (-58%) |

**Alert scorecard** (1201 FOMO alerts logged, 22 bought; 125 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1054 | -29% | -40% | 21% | -20% | -29% |
| 6 hours | 856 | -45% | -79% | 18% | -78% | -45% |
| 24 hours | 385 | -56% | -80% | 10% | -95% | -56% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 489 | -24% | -34% | 22% |
| 1 hour | Not trending | 562 | -33% | -48% | 21% |
| 1 hour | Graduated | 870 | -19% | -27% | 24% |
| 1 hour | Still bonding | 183 | -77% | -100% | 8% |
| 6 hours | Trending | 382 | -39% | -76% | 20% |
| 6 hours | Not trending | 470 | -50% | -83% | 17% |
| 6 hours | Graduated | 717 | -38% | -69% | 21% |
| 6 hours | Still bonding | 138 | -82% | -100% | 4% |
| 24 hours | Trending | 173 | -60% | -85% | 7% |
| 24 hours | Not trending | 208 | -52% | -77% | 12% |
| 24 hours | Graduated | 350 | -54% | -79% | 10% |
| 24 hours | Still bonding | 34 | -79% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 286 | -10% | -31% | 20% |
| 1 hour | Not copycat | 768 | -36% | -46% | 22% |
| 6 hours | Copycat | 234 | -36% | -80% | 18% |
| 6 hours | Not copycat | 622 | -49% | -78% | 18% |
| 24 hours | Copycat | 100 | -45% | -79% | 10% |
| 24 hours | Not copycat | 285 | -60% | -83% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 494 | -28% | -34% | -47% | -73% | -63% | -82% |
| skip: top traders already selling | 287 | -45% | -53% | -66% | -82% | -78% | -85% |
| skip: only … top traders still holding | 206 | -13% | -74% | -14% | -84% | -22% | -82% |
| skip: coin is … min old | 102 | -15% | -8% | -31% | -25% | -37% | -45% |
| skip: liquidity only $… | 71 | -76% | -100% | -87% | -100% | -82% | -100% |
| skip: no DEX Screener price yet | 47 | - | - | - | - | - | - |
| skip: top traders only bought $… | 39 | -32% | -17% | -40% | -100% | -6% | -5% |
| skip: market cap $… outside range | 32 | +6% | +1% | -35% | -16% | +49% | +11% |
| skip: already holding it | 11 | -11% | -48% | -53% | -88% | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 5 | -43% | -43% | - | - | - | - |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | -50% | -50% | - | - |

## Coinbase trend rules

- Not started yet.
