# Paper-trading scoreboard

Updated 2026-11-30 23:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $38.96 (-22.1%) = cash $35.04 + open coins $3.92 (started $50.00)
- Closed trades: 16 | wins 4 | open 2
- Profit: -$10.02 | average win +$4.58 | average loss -$2.36
- Profit without the single best trade: -$15.76
- How trades ended: stop loss 12, take profit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 🟢 | 11-30 22:40 | $2.47 | -18% |
| XORA | 11-30 22:55 | $2.47 | -23% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 14:45 | fuck | -$4.35 | stop loss (-100%) |
| 11-30 17:05 | FN∞ | -$1.30 | stop loss (-54%) |
| 11-30 19:40 | coin | -$1.17 | stop loss (-50%) |
| 11-30 19:55 | Arrow | -$1.87 | stop loss (-84%) |
| 11-30 20:35 | Winston | +$3.70 | take profit (+182%) |
| 11-30 21:05 | DOG | -$0.96 | stop loss (-40%) |
| 11-30 21:25 | Winston | -$1.06 | stop loss (-45%) |
| 11-30 21:25 | geeg | +$5.74 | take profit (+261%) |
| 11-30 21:20 | PQCWALLET | -$1.25 | stop loss (-55%) |
| 11-30 23:05 | MOG | -$1.17 | stop loss (-46%) |

**Alert scorecard** (1071 FOMO alerts logged, 18 bought; 101 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 914 | -27% | -40% | 22% | -17% | -28% |
| 6 hours | 734 | -42% | -77% | 19% | -74% | -41% |
| 24 hours | 272 | -50% | -79% | 12% | -97% | -50% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 420 | -22% | -33% | 22% |
| 1 hour | Not trending | 491 | -32% | -48% | 21% |
| 1 hour | Graduated | 757 | -17% | -27% | 25% |
| 1 hour | Still bonding | 156 | -78% | -100% | 6% |
| 6 hours | Trending | 339 | -35% | -70% | 21% |
| 6 hours | Not trending | 391 | -47% | -82% | 17% |
| 6 hours | Graduated | 646 | -38% | -69% | 20% |
| 6 hours | Still bonding | 87 | -73% | -100% | 6% |
| 24 hours | Trending | 117 | -54% | -85% | 9% |
| 24 hours | Not trending | 151 | -47% | -77% | 16% |
| 24 hours | Graduated | 239 | -47% | -77% | 13% |
| 24 hours | Still bonding | 32 | -78% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 259 | -7% | -31% | 20% |
| 1 hour | Not copycat | 655 | -35% | -45% | 22% |
| 6 hours | Copycat | 189 | -29% | -78% | 19% |
| 6 hours | Not copycat | 545 | -46% | -75% | 19% |
| 24 hours | Copycat | 91 | -42% | -79% | 10% |
| 24 hours | Not copycat | 181 | -54% | -82% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 470 | -26% | -31% | -44% | -70% | -55% | -82% |
| skip: top traders already selling | 233 | -51% | -56% | -61% | -81% | -78% | -85% |
| skip: only … top traders still holding | 177 | -3% | -72% | -3% | -84% | -9% | -81% |
| skip: coin is … min old | 86 | -15% | -8% | -31% | -26% | -41% | -53% |
| skip: liquidity only $… | 64 | -79% | -100% | -84% | -100% | -81% | -100% |
| skip: no DEX Screener price yet | 41 | - | - | - | - | - | - |
| skip: top traders only bought $… | 35 | -31% | -17% | -24% | -67% | -9% | -8% |
| skip: market cap $… outside range | 28 | +7% | +2% | -45% | -100% | +49% | +11% |
| skip: already holding it | 8 | +37% | -15% | -18% | -18% | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 3 | -54% | -54% | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
