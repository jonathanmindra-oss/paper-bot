# Paper-trading scoreboard

Updated 2026-11-30 18:30 UTC. Fake money only.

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

**Alert scorecard** (854 FOMO alerts logged, 8 bought; 29 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 741 | -24% | -36% | 24% | -33% | -24% |
| 6 hours | 593 | -42% | -73% | 17% | -67% | -42% |
| 24 hours | 115 | -39% | -80% | 18% | -97% | -38% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 345 | -18% | -29% | 25% |
| 1 hour | Not trending | 393 | -29% | -45% | 23% |
| 1 hour | Graduated | 646 | -16% | -27% | 27% |
| 1 hour | Still bonding | 94 | -76% | -100% | 4% |
| 6 hours | Trending | 279 | -45% | -75% | 15% |
| 6 hours | Not trending | 310 | -39% | -72% | 19% |
| 6 hours | Graduated | 529 | -39% | -65% | 19% |
| 6 hours | Still bonding | 63 | -66% | -100% | 5% |
| 24 hours | Trending | 41 | -51% | -77% | 10% |
| 24 hours | Not trending | 71 | -30% | -80% | 24% |
| 24 hours | Graduated | 100 | -36% | -79% | 19% |
| 24 hours | Still bonding | 15 | -56% | -100% | 13% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 190 | +6% | -27% | 24% |
| 1 hour | Not copycat | 551 | -34% | -41% | 24% |
| 6 hours | Copycat | 135 | -18% | -74% | 18% |
| 6 hours | Not copycat | 458 | -49% | -72% | 17% |
| 24 hours | Copycat | 32 | +4% | -80% | 22% |
| 24 hours | Not copycat | 83 | -55% | -78% | 17% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 398 | -24% | -27% | -51% | -70% | -54% | -81% |
| skip: top traders already selling | 147 | -54% | -63% | -65% | -81% | -77% | -89% |
| skip: only … top traders still holding | 135 | +13% | -70% | +8% | -83% | +61% | -63% |
| skip: coin is … min old | 68 | -16% | -6% | -23% | -24% | -37% | -59% |
| skip: liquidity only $… | 46 | -79% | -100% | -90% | -100% | -74% | -95% |
| skip: top traders only bought $… | 30 | -25% | -12% | +40% | -10% | -59% | -59% |
| skip: market cap $… outside range | 23 | +15% | +17% | +20% | +8% | +167% | +167% |
| skip: no DEX Screener price yet | 18 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |

## Coinbase trend rules

- Not started yet.
