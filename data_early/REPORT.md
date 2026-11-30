# Paper-trading scoreboard

Updated 2026-11-30 17:35 UTC. Fake money only.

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

**Alert scorecard** (807 FOMO alerts logged, 8 bought; 18 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 694 | -20% | -33% | 26% | -23% | -20% |
| 6 hours | 575 | -40% | -71% | 18% | -67% | -40% |
| 24 hours | 71 | -68% | -81% | 6% | -97% | -67% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 329 | -17% | -29% | 26% |
| 1 hour | Not trending | 362 | -24% | -40% | 24% |
| 1 hour | Graduated | 619 | -15% | -26% | 28% |
| 1 hour | Still bonding | 74 | -69% | -100% | 5% |
| 6 hours | Trending | 269 | -43% | -71% | 16% |
| 6 hours | Not trending | 302 | -38% | -70% | 20% |
| 6 hours | Graduated | 511 | -37% | -62% | 20% |
| 6 hours | Still bonding | 63 | -66% | -100% | 5% |
| 24 hours | Trending | 23 | -64% | -68% | 4% |
| 24 hours | Not trending | 45 | -69% | -82% | 7% |
| 24 hours | Graduated | 64 | -64% | -80% | 6% |
| 24 hours | Still bonding | 7 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 173 | +12% | -24% | 26% |
| 1 hour | Not copycat | 521 | -31% | -38% | 25% |
| 6 hours | Copycat | 135 | -18% | -74% | 18% |
| 6 hours | Not copycat | 440 | -47% | -69% | 18% |
| 24 hours | Copycat | 22 | -70% | -81% | 5% |
| 24 hours | Not copycat | 49 | -66% | -83% | 6% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 387 | -23% | -27% | -49% | -65% | -65% | -81% |
| skip: top traders already selling | 126 | -51% | -60% | -65% | -81% | -72% | -85% |
| skip: only … top traders still holding | 125 | +26% | -69% | +8% | -83% | -72% | -81% |
| skip: coin is … min old | 68 | -16% | -6% | -23% | -24% | -39% | -63% |
| skip: liquidity only $… | 41 | -75% | -100% | -90% | -100% | -80% | -100% |
| skip: top traders only bought $… | 25 | +17% | +2% | +40% | -10% | -59% | -59% |
| skip: market cap $… outside range | 22 | +18% | +17% | +20% | +8% | - | - |
| skip: no DEX Screener price yet | 13 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |

## Coinbase trend rules

- Not started yet.
