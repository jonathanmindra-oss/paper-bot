# Paper-trading scoreboard

Updated 2026-11-30 15:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.32 (-21.4%) = cash $39.32 + open coins $0.00 (started $50.00)
- Closed trades: 7 | wins 2 | open 0
- Profit: -$10.68 | average win +$4.44 | average loss -$3.91
- Profit without the single best trade: -$15.67
- How trades ended: stop loss 5, take profit 2

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |
| 11-30 04:55 | Peepleware | -$2.39 | stop loss (-51%) |
| 11-30 04:20 | Calloor | -$3.80 | stop loss (-82%) |
| 11-30 05:55 | NPC | +$3.88 | take profit (+102%) |
| 11-30 14:45 | fuck | -$4.35 | stop loss (-100%) |

**Alert scorecard** (308 FOMO alerts logged, 7 bought; 369 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 271 | -11% | -38% | 22% | -8% | -11% |
| 6 hours | 263 | -30% | -76% | 19% | -67% | -29% |
| 24 hours | 23 | -63% | -80% | 4% | -100% | -61% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 88 | -5% | -21% | 25% |
| 1 hour | Not trending | 180 | -15% | -65% | 19% |
| 1 hour | Graduated | 210 | +3% | -21% | 26% |
| 1 hour | Still bonding | 60 | -62% | -100% | 7% |
| 6 hours | Trending | 86 | -29% | -69% | 15% |
| 6 hours | Not trending | 173 | -30% | -80% | 21% |
| 6 hours | Graduated | 202 | -19% | -53% | 23% |
| 6 hours | Still bonding | 60 | -65% | -100% | 5% |
| 24 hours | Trending | 5 | -63% | -46% | 0% |
| 24 hours | Not trending | 15 | -62% | -90% | 7% |
| 24 hours | Graduated | 19 | -55% | -70% | 5% |
| 24 hours | Still bonding | 4 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 80 | +56% | -20% | 22% |
| 1 hour | Not copycat | 191 | -40% | -68% | 21% |
| 6 hours | Copycat | 84 | +13% | -69% | 23% |
| 6 hours | Not copycat | 179 | -49% | -84% | 17% |
| 24 hours | Copycat | 13 | -73% | -80% | 0% |
| 24 hours | Not copycat | 10 | -50% | -82% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 369 | -25% | -30% | -49% | -64% | -55% | -80% |
| skip: only … top traders still holding | 91 | +47% | -66% | +10% | -83% | -56% | -64% |
| skip: top traders already selling | 84 | -48% | -53% | -64% | -81% | -73% | -79% |
| skip: coin is … min old | 63 | -20% | -9% | -23% | -24% | +20% | +20% |
| skip: liquidity only $… | 31 | -75% | -100% | -90% | -100% | -73% | -95% |
| skip: top traders only bought $… | 10 | +32% | +1% | +40% | -10% | -59% | -59% |
| skip: too big too young | 8 | -100% | -100% | - | - | - | - |
| skip: market cap $… outside range | 7 | +19% | +2% | +20% | +8% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |

## Coinbase trend rules

- Not started yet.
