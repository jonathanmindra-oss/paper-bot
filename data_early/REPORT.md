# Paper-trading scoreboard

Updated 2026-11-30 22:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $40.28 (-19.4%) = cash $38.68 + open coins $1.60 (started $50.00)
- Closed trades: 15 | wins 4 | open 1
- Profit: -$8.85 | average win +$4.58 | average loss -$2.47
- Profit without the single best trade: -$14.59
- How trades ended: stop loss 11, take profit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 🟢 | 11-30 22:40 | $2.47 | -35% |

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

**Alert scorecard** (1052 FOMO alerts logged, 16 bought; 96 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 898 | -27% | -39% | 22% | -17% | -27% |
| 6 hours | 716 | -41% | -77% | 18% | -74% | -41% |
| 24 hours | 257 | -49% | -79% | 13% | -97% | -48% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 412 | -21% | -33% | 23% |
| 1 hour | Not trending | 483 | -32% | -48% | 21% |
| 1 hour | Graduated | 749 | -17% | -27% | 25% |
| 1 hour | Still bonding | 148 | -78% | -100% | 7% |
| 6 hours | Trending | 332 | -35% | -71% | 20% |
| 6 hours | Not trending | 380 | -47% | -81% | 17% |
| 6 hours | Graduated | 634 | -37% | -69% | 20% |
| 6 hours | Still bonding | 81 | -73% | -100% | 4% |
| 24 hours | Trending | 114 | -53% | -84% | 9% |
| 24 hours | Not trending | 139 | -44% | -77% | 17% |
| 24 hours | Graduated | 227 | -45% | -77% | 14% |
| 24 hours | Still bonding | 29 | -77% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 255 | -7% | -32% | 20% |
| 1 hour | Not copycat | 643 | -35% | -44% | 23% |
| 6 hours | Copycat | 181 | -28% | -78% | 18% |
| 6 hours | Not copycat | 535 | -46% | -75% | 19% |
| 24 hours | Copycat | 87 | -41% | -79% | 10% |
| 24 hours | Not copycat | 170 | -53% | -80% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 465 | -26% | -31% | -44% | -70% | -53% | -82% |
| skip: top traders already selling | 224 | -50% | -56% | -62% | -81% | -78% | -85% |
| skip: only … top traders still holding | 174 | -3% | -72% | -1% | -84% | -2% | -81% |
| skip: coin is … min old | 86 | -16% | -8% | -31% | -26% | -41% | -53% |
| skip: liquidity only $… | 63 | -77% | -100% | -84% | -100% | -81% | -100% |
| skip: no DEX Screener price yet | 40 | - | - | - | - | - | - |
| skip: top traders only bought $… | 35 | -31% | -17% | -6% | -16% | -9% | -8% |
| skip: market cap $… outside range | 28 | +7% | +2% | -47% | -100% | +49% | +11% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 5 | +37% | -15% | -18% | -18% | - | - |
| skip: bought it recently | 3 | - | - | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
