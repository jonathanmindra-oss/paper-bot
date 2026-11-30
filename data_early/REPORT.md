# Paper-trading scoreboard

Updated 2026-11-30 21:30 UTC. Fake money only.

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

**Alert scorecard** (978 FOMO alerts logged, 15 bought; 86 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 844 | -27% | -38% | 23% | -42% | -27% |
| 6 hours | 667 | -40% | -75% | 18% | -71% | -40% |
| 24 hours | 214 | -49% | -77% | 13% | -97% | -48% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 384 | -21% | -32% | 23% |
| 1 hour | Not trending | 457 | -32% | -49% | 21% |
| 1 hour | Graduated | 709 | -17% | -27% | 26% |
| 1 hour | Still bonding | 134 | -80% | -100% | 4% |
| 6 hours | Trending | 313 | -36% | -72% | 19% |
| 6 hours | Not trending | 350 | -43% | -77% | 18% |
| 6 hours | Graduated | 599 | -37% | -69% | 20% |
| 6 hours | Still bonding | 67 | -68% | -100% | 4% |
| 24 hours | Trending | 84 | -58% | -82% | 6% |
| 24 hours | Not trending | 126 | -42% | -77% | 18% |
| 24 hours | Graduated | 188 | -45% | -72% | 14% |
| 24 hours | Still bonding | 25 | -73% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 230 | -3% | -30% | 22% |
| 1 hour | Not copycat | 614 | -36% | -45% | 23% |
| 6 hours | Copycat | 161 | -22% | -77% | 19% |
| 6 hours | Not copycat | 506 | -46% | -73% | 18% |
| 24 hours | Copycat | 70 | -31% | -75% | 13% |
| 24 hours | Not copycat | 144 | -57% | -80% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 455 | -26% | -31% | -45% | -71% | -60% | -82% |
| skip: top traders already selling | 193 | -53% | -63% | -65% | -81% | -74% | -80% |
| skip: only … top traders still holding | 161 | +0% | -70% | +7% | -83% | +19% | -64% |
| skip: coin is … min old | 78 | -15% | -6% | -31% | -26% | -42% | -57% |
| skip: liquidity only $… | 54 | -80% | -100% | -83% | -100% | -81% | -100% |
| skip: no DEX Screener price yet | 34 | - | - | - | - | - | - |
| skip: top traders only bought $… | 33 | -32% | -12% | +40% | -10% | -22% | -10% |
| skip: market cap $… outside range | 27 | +9% | +9% | +5% | +4% | +49% | +11% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 5 | -13% | -28% | -18% | -18% | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
