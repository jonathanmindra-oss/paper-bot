# Paper-trading scoreboard

Updated 2026-12-01 02:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.03 (-29.9%) = cash $31.41 + open coins $3.62 (started $50.00)
- Closed trades: 19 | wins 4 | open 2
- Profit: -$14.31 | average win +$4.58 | average loss -$2.17
- Profit without the single best trade: -$20.05
- How trades ended: stop loss 15, take profit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| pork | 12-01 01:45 | $2.14 | -5% |
| LMSM | 12-01 01:55 | $2.14 | -25% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 19:55 | Arrow | -$1.87 | stop loss (-84%) |
| 11-30 20:35 | Winston | +$3.70 | take profit (+182%) |
| 11-30 21:05 | DOG | -$0.96 | stop loss (-40%) |
| 11-30 21:25 | Winston | -$1.06 | stop loss (-45%) |
| 11-30 21:25 | geeg | +$5.74 | take profit (+261%) |
| 11-30 21:20 | PQCWALLET | -$1.25 | stop loss (-55%) |
| 12-01 00:10 | 🟢 | -$1.14 | stop loss (-45%) |
| 11-30 23:25 | XORA | -$2.00 | stop loss (-81%) |
| 11-30 23:05 | MOG | -$1.17 | stop loss (-46%) |
| 11-30 23:35 | Uribo | -$1.15 | stop loss (-49%) |

**Alert scorecard** (1185 FOMO alerts logged, 21 bought; 124 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1043 | -29% | -40% | 21% | -20% | -29% |
| 6 hours | 834 | -44% | -78% | 19% | -78% | -44% |
| 24 hours | 362 | -54% | -80% | 10% | -95% | -54% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 482 | -24% | -34% | 22% |
| 1 hour | Not trending | 558 | -33% | -48% | 21% |
| 1 hour | Graduated | 859 | -19% | -27% | 24% |
| 1 hour | Still bonding | 183 | -77% | -100% | 8% |
| 6 hours | Trending | 367 | -38% | -72% | 21% |
| 6 hours | Not trending | 463 | -50% | -82% | 17% |
| 6 hours | Graduated | 705 | -38% | -69% | 21% |
| 6 hours | Still bonding | 128 | -80% | -100% | 4% |
| 24 hours | Trending | 160 | -58% | -85% | 8% |
| 24 hours | Not trending | 198 | -51% | -77% | 13% |
| 24 hours | Graduated | 327 | -52% | -78% | 11% |
| 24 hours | Still bonding | 34 | -79% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 282 | -9% | -30% | 20% |
| 1 hour | Not copycat | 761 | -36% | -47% | 22% |
| 6 hours | Copycat | 221 | -33% | -78% | 19% |
| 6 hours | Not copycat | 613 | -48% | -77% | 18% |
| 24 hours | Copycat | 95 | -43% | -79% | 11% |
| 24 hours | Not copycat | 267 | -58% | -82% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 493 | -28% | -34% | -47% | -74% | -61% | -82% |
| skip: top traders already selling | 281 | -46% | -56% | -65% | -81% | -78% | -85% |
| skip: only … top traders still holding | 203 | -12% | -75% | -11% | -84% | -21% | -83% |
| skip: coin is … min old | 101 | -14% | -8% | -30% | -24% | -37% | -45% |
| skip: liquidity only $… | 70 | -76% | -100% | -86% | -100% | -82% | -100% |
| skip: no DEX Screener price yet | 46 | - | - | - | - | - | - |
| skip: top traders only bought $… | 39 | -32% | -17% | -40% | -100% | -6% | -5% |
| skip: market cap $… outside range | 31 | +6% | +1% | -35% | -16% | +49% | +11% |
| skip: already holding it | 10 | -11% | -48% | -18% | -18% | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 5 | -43% | -43% | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | -50% | -50% | - | - |

## Coinbase trend rules

- Not started yet.
