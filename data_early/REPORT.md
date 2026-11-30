# Paper-trading scoreboard

Updated 2026-11-30 22:30 UTC. Fake money only.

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

**Alert scorecard** (1042 FOMO alerts logged, 15 bought; 94 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 889 | -27% | -39% | 22% | -17% | -27% |
| 6 hours | 704 | -41% | -76% | 18% | -71% | -41% |
| 24 hours | 247 | -48% | -79% | 13% | -97% | -47% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 409 | -21% | -33% | 23% |
| 1 hour | Not trending | 477 | -32% | -50% | 21% |
| 1 hour | Graduated | 741 | -17% | -27% | 25% |
| 1 hour | Still bonding | 147 | -78% | -100% | 6% |
| 6 hours | Trending | 326 | -36% | -71% | 20% |
| 6 hours | Not trending | 374 | -46% | -80% | 17% |
| 6 hours | Graduated | 625 | -37% | -69% | 20% |
| 6 hours | Still bonding | 78 | -72% | -100% | 4% |
| 24 hours | Trending | 107 | -52% | -83% | 8% |
| 24 hours | Not trending | 136 | -44% | -77% | 18% |
| 24 hours | Graduated | 218 | -44% | -75% | 14% |
| 24 hours | Still bonding | 28 | -76% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 252 | -6% | -32% | 20% |
| 1 hour | Not copycat | 637 | -35% | -44% | 23% |
| 6 hours | Copycat | 176 | -27% | -78% | 18% |
| 6 hours | Not copycat | 528 | -46% | -74% | 19% |
| 24 hours | Copycat | 83 | -39% | -79% | 11% |
| 24 hours | Not copycat | 164 | -52% | -80% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 463 | -26% | -31% | -44% | -70% | -52% | -82% |
| skip: top traders already selling | 219 | -50% | -56% | -63% | -81% | -76% | -85% |
| skip: only … top traders still holding | 172 | -4% | -73% | +2% | -84% | +1% | -81% |
| skip: coin is … min old | 86 | -16% | -8% | -31% | -26% | -43% | -53% |
| skip: liquidity only $… | 62 | -77% | -100% | -84% | -100% | -81% | -100% |
| skip: no DEX Screener price yet | 40 | - | - | - | - | - | - |
| skip: top traders only bought $… | 35 | -32% | -12% | +16% | -12% | -9% | -8% |
| skip: market cap $… outside range | 28 | +7% | +2% | -51% | -100% | +49% | +11% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 5 | +37% | -15% | -18% | -18% | - | - |
| skip: bought it recently | 2 | - | - | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
