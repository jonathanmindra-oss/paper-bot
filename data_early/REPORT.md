# Paper-trading scoreboard

Updated 2026-11-30 21:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.15 (-17.7%) = cash $41.15 + open coins $0.00 (started $50.00)
- Closed trades: 15 | wins 4 | open 0
- Profit: -$8.85 | average win +$4.58 | average loss -$2.47
- Profit without the single best trade: -$14.59
- How trades ended: stop loss 11, take profit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 05:55 | NPC | +$3.88 | take profit (+102%) |
| 11-30 14:45 | fuck | -$4.35 | stop loss (-100%) |
| 11-30 17:05 | FN∞ | -$1.30 | stop loss (-54%) |
| 11-30 19:40 | coin | -$1.17 | stop loss (-50%) |
| 11-30 19:55 | Arrow | -$1.87 | stop loss (-84%) |
| 11-30 20:35 | Winston | +$3.70 | take profit (+182%) |
| 11-30 21:05 | DOG | -$0.96 | stop loss (-40%) |
| 11-30 21:25 | Winston | -$1.06 | stop loss (-45%) |
| 11-30 21:25 | geeg | +$5.74 | take profit (+261%) |
| 11-30 21:20 | PQCWALLET | -$1.25 | stop loss (-55%) |

**Alert scorecard** (1000 FOMO alerts logged, 15 bought; 90 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 857 | -28% | -40% | 22% | -44% | -28% |
| 6 hours | 675 | -40% | -75% | 18% | -71% | -40% |
| 24 hours | 218 | -49% | -77% | 13% | -97% | -49% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 393 | -22% | -33% | 23% |
| 1 hour | Not trending | 461 | -33% | -50% | 21% |
| 1 hour | Graduated | 715 | -17% | -27% | 26% |
| 1 hour | Still bonding | 141 | -81% | -100% | 4% |
| 6 hours | Trending | 315 | -36% | -72% | 19% |
| 6 hours | Not trending | 356 | -43% | -77% | 18% |
| 6 hours | Graduated | 605 | -37% | -69% | 20% |
| 6 hours | Still bonding | 69 | -69% | -100% | 4% |
| 24 hours | Trending | 87 | -58% | -82% | 6% |
| 24 hours | Not trending | 127 | -42% | -77% | 18% |
| 24 hours | Graduated | 192 | -46% | -72% | 14% |
| 24 hours | Still bonding | 25 | -73% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 238 | -5% | -32% | 21% |
| 1 hour | Not copycat | 619 | -37% | -45% | 23% |
| 6 hours | Copycat | 164 | -23% | -77% | 18% |
| 6 hours | Not copycat | 511 | -45% | -73% | 18% |
| 24 hours | Copycat | 71 | -31% | -73% | 13% |
| 24 hours | Not copycat | 147 | -58% | -82% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 459 | -26% | -31% | -45% | -70% | -60% | -82% |
| skip: top traders already selling | 201 | -54% | -63% | -66% | -81% | -74% | -80% |
| skip: only … top traders still holding | 163 | -3% | -73% | +11% | -83% | +15% | -70% |
| skip: coin is … min old | 81 | -16% | -7% | -31% | -26% | -43% | -57% |
| skip: liquidity only $… | 58 | -80% | -100% | -83% | -100% | -81% | -100% |
| skip: no DEX Screener price yet | 37 | - | - | - | - | - | - |
| skip: top traders only bought $… | 35 | -32% | -12% | +40% | -10% | -22% | -10% |
| skip: market cap $… outside range | 27 | +9% | +9% | -24% | -1% | +49% | +11% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 5 | -13% | -28% | -18% | -18% | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
