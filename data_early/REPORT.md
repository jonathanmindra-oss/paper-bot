# Paper-trading scoreboard

Updated 2026-11-30 14:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $43.60 (-12.8%) = cash $39.30 + open coins $4.30 (started $50.00)
- Closed trades: 6 | wins 2 | open 1
- Profit: -$6.33 | average win +$4.44 | average loss -$3.80
- Profit without the single best trade: -$11.32
- How trades ended: stop loss 4, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| fuck | 11-30 14:40 | $4.37 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |
| 11-30 04:55 | Peepleware | -$2.39 | stop loss (-51%) |
| 11-30 04:20 | Calloor | -$3.80 | stop loss (-82%) |
| 11-30 05:55 | NPC | +$3.88 | take profit (+102%) |

**Alert scorecard** (296 FOMO alerts logged, 7 bought; 359 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 266 | -10% | -37% | 22% | -8% | -10% |
| 6 hours | 261 | -29% | -76% | 18% | -67% | -29% |
| 24 hours | 23 | -63% | -80% | 4% | -100% | -61% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 88 | -5% | -21% | 25% |
| 1 hour | Not trending | 175 | -12% | -61% | 20% |
| 1 hour | Graduated | 205 | +6% | -21% | 26% |
| 1 hour | Still bonding | 60 | -62% | -100% | 7% |
| 6 hours | Trending | 86 | -29% | -69% | 15% |
| 6 hours | Not trending | 171 | -29% | -80% | 20% |
| 6 hours | Graduated | 201 | -19% | -54% | 22% |
| 6 hours | Still bonding | 59 | -64% | -100% | 5% |
| 24 hours | Trending | 5 | -63% | -46% | 0% |
| 24 hours | Not trending | 15 | -62% | -90% | 7% |
| 24 hours | Graduated | 19 | -55% | -70% | 5% |
| 24 hours | Still bonding | 4 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 80 | +56% | -20% | 22% |
| 1 hour | Not copycat | 186 | -38% | -62% | 22% |
| 6 hours | Copycat | 83 | +13% | -69% | 22% |
| 6 hours | Not copycat | 178 | -49% | -84% | 17% |
| 24 hours | Copycat | 13 | -73% | -80% | 0% |
| 24 hours | Not copycat | 10 | -50% | -82% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 359 | -27% | -30% | -49% | -65% | -55% | -80% |
| skip: only … top traders still holding | 87 | +47% | -66% | +10% | -83% | -56% | -64% |
| skip: top traders already selling | 84 | -47% | -50% | -64% | -81% | -73% | -79% |
| skip: coin is … min old | 60 | -20% | -9% | -24% | -25% | +20% | +20% |
| skip: liquidity only $… | 31 | -75% | -100% | -89% | -100% | -73% | -95% |
| skip: top traders only bought $… | 10 | +32% | +1% | +40% | -10% | -59% | -59% |
| skip: market cap $… outside range | 7 | +19% | +2% | +20% | +8% | - | - |
| skip: too big too young | 5 | - | - | - | - | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |

## Coinbase trend rules

- Not started yet.
