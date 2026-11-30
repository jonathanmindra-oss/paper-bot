# Paper-trading scoreboard

Updated 2026-11-30 18:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $38.02 (-24.0%) = cash $38.02 + open coins $0.00 (started $50.00)
- Closed trades: 8 | wins 2 | open 0
- Profit: -$11.98 | average win +$4.44 | average loss -$3.48
- Profit without the single best trade: -$16.97
- How trades ended: stop loss 6, take profit 2

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |
| 11-30 04:55 | Peepleware | -$2.39 | stop loss (-51%) |
| 11-30 04:20 | Calloor | -$3.80 | stop loss (-82%) |
| 11-30 05:55 | NPC | +$3.88 | take profit (+102%) |
| 11-30 14:45 | fuck | -$4.35 | stop loss (-100%) |
| 11-30 17:05 | FN∞ | -$1.30 | stop loss (-54%) |

**Alert scorecard** (835 FOMO alerts logged, 8 bought; 22 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 716 | -22% | -34% | 25% | -33% | -22% |
| 6 hours | 585 | -41% | -72% | 18% | -67% | -41% |
| 24 hours | 91 | -61% | -81% | 11% | -97% | -61% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 340 | -18% | -29% | 26% |
| 1 hour | Not trending | 373 | -26% | -41% | 24% |
| 1 hour | Graduated | 635 | -15% | -27% | 27% |
| 1 hour | Still bonding | 80 | -72% | -100% | 5% |
| 6 hours | Trending | 275 | -44% | -73% | 16% |
| 6 hours | Not trending | 306 | -38% | -72% | 20% |
| 6 hours | Graduated | 521 | -38% | -64% | 19% |
| 6 hours | Still bonding | 63 | -66% | -100% | 5% |
| 24 hours | Trending | 33 | -67% | -77% | 3% |
| 24 hours | Not trending | 55 | -57% | -81% | 16% |
| 24 hours | Graduated | 82 | -61% | -80% | 11% |
| 24 hours | Still bonding | 9 | -69% | -100% | 11% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 183 | +9% | -24% | 25% |
| 1 hour | Not copycat | 533 | -32% | -39% | 25% |
| 6 hours | Copycat | 135 | -18% | -74% | 18% |
| 6 hours | Not copycat | 450 | -48% | -71% | 18% |
| 24 hours | Copycat | 23 | -60% | -81% | 9% |
| 24 hours | Not copycat | 68 | -62% | -84% | 12% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 391 | -23% | -27% | -50% | -69% | -65% | -82% |
| skip: top traders already selling | 137 | -52% | -61% | -65% | -81% | -76% | -91% |
| skip: only … top traders still holding | 130 | +19% | -69% | +8% | -83% | -46% | -81% |
| skip: coin is … min old | 68 | -16% | -6% | -23% | -24% | -40% | -63% |
| skip: liquidity only $… | 45 | -75% | -100% | -90% | -100% | -71% | -100% |
| skip: top traders only bought $… | 29 | -9% | +1% | +40% | -10% | -59% | -59% |
| skip: market cap $… outside range | 23 | +16% | +17% | +20% | +8% | +160% | +160% |
| skip: no DEX Screener price yet | 16 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |

## Coinbase trend rules

- Not started yet.
