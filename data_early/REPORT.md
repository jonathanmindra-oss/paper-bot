# Paper-trading scoreboard

Updated 2026-11-30 23:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.23 (-21.5%) = cash $35.04 + open coins $4.19 (started $50.00)
- Closed trades: 16 | wins 4 | open 2
- Profit: -$10.02 | average win +$4.58 | average loss -$2.36
- Profit without the single best trade: -$15.76
- How trades ended: stop loss 12, take profit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 🟢 | 11-30 22:40 | $2.47 | -3% |
| XORA | 11-30 22:55 | $2.47 | -27% |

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

**Alert scorecard** (1069 FOMO alerts logged, 18 bought; 99 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 910 | -27% | -39% | 22% | -17% | -27% |
| 6 hours | 730 | -42% | -77% | 19% | -74% | -41% |
| 24 hours | 269 | -50% | -79% | 13% | -97% | -50% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 417 | -22% | -33% | 22% |
| 1 hour | Not trending | 490 | -32% | -48% | 21% |
| 1 hour | Graduated | 757 | -17% | -27% | 25% |
| 1 hour | Still bonding | 152 | -78% | -100% | 7% |
| 6 hours | Trending | 338 | -35% | -70% | 21% |
| 6 hours | Not trending | 388 | -47% | -82% | 17% |
| 6 hours | Graduated | 643 | -38% | -69% | 21% |
| 6 hours | Still bonding | 86 | -72% | -100% | 6% |
| 24 hours | Trending | 117 | -54% | -85% | 9% |
| 24 hours | Not trending | 148 | -46% | -77% | 16% |
| 24 hours | Graduated | 236 | -46% | -77% | 14% |
| 24 hours | Still bonding | 32 | -78% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 259 | -7% | -31% | 20% |
| 1 hour | Not copycat | 651 | -35% | -44% | 23% |
| 6 hours | Copycat | 187 | -29% | -78% | 19% |
| 6 hours | Not copycat | 543 | -46% | -75% | 19% |
| 24 hours | Copycat | 91 | -42% | -79% | 10% |
| 24 hours | Not copycat | 178 | -54% | -82% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 468 | -26% | -31% | -44% | -70% | -54% | -81% |
| skip: top traders already selling | 232 | -50% | -56% | -61% | -81% | -78% | -85% |
| skip: only … top traders still holding | 177 | -3% | -72% | -2% | -84% | -8% | -82% |
| skip: coin is … min old | 86 | -15% | -8% | -31% | -26% | -41% | -53% |
| skip: liquidity only $… | 64 | -78% | -100% | -84% | -100% | -81% | -100% |
| skip: no DEX Screener price yet | 41 | - | - | - | - | - | - |
| skip: top traders only bought $… | 35 | -31% | -17% | -20% | -40% | -9% | -8% |
| skip: market cap $… outside range | 28 | +7% | +2% | -45% | -100% | +49% | +11% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 7 | +37% | -15% | -18% | -18% | - | - |
| skip: bought it recently | 3 | -54% | -54% | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
