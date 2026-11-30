# Paper-trading scoreboard

Updated 2026-11-30 16:15 UTC. Fake money only.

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

**Alert scorecard** (727 FOMO alerts logged, 7 bought; 10 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 647 | -19% | -33% | 24% | -23% | -19% |
| 6 hours | 561 | -39% | -70% | 18% | -67% | -39% |
| 24 hours | 33 | -61% | -80% | 3% | -100% | -59% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 311 | -16% | -27% | 26% |
| 1 hour | Not trending | 333 | -23% | -40% | 22% |
| 1 hour | Graduated | 583 | -14% | -27% | 26% |
| 1 hour | Still bonding | 63 | -64% | -100% | 6% |
| 6 hours | Trending | 263 | -42% | -71% | 16% |
| 6 hours | Not trending | 294 | -37% | -69% | 20% |
| 6 hours | Graduated | 499 | -36% | -61% | 20% |
| 6 hours | Still bonding | 61 | -65% | -100% | 5% |
| 24 hours | Trending | 9 | -50% | -44% | 0% |
| 24 hours | Not trending | 21 | -64% | -82% | 5% |
| 24 hours | Graduated | 29 | -55% | -79% | 3% |
| 24 hours | Still bonding | 4 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 153 | +15% | -30% | 20% |
| 1 hour | Not copycat | 494 | -30% | -36% | 26% |
| 6 hours | Copycat | 132 | -17% | -73% | 18% |
| 6 hours | Not copycat | 429 | -46% | -68% | 18% |
| 24 hours | Copycat | 15 | -74% | -80% | 0% |
| 24 hours | Not copycat | 18 | -49% | -73% | 6% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 379 | -24% | -28% | -48% | -63% | -55% | -80% |
| skip: only … top traders still holding | 102 | +39% | -69% | +10% | -83% | -56% | -64% |
| skip: top traders already selling | 102 | -48% | -53% | -65% | -81% | -73% | -79% |
| skip: coin is … min old | 66 | -19% | -8% | -23% | -24% | +20% | +20% |
| skip: liquidity only $… | 35 | -75% | -100% | -90% | -100% | -73% | -95% |
| skip: market cap $… outside range | 16 | +19% | +2% | +20% | +8% | - | - |
| skip: top traders only bought $… | 12 | +32% | +1% | +40% | -10% | -59% | -59% |
| skip: no DEX Screener price yet | 8 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |

## Coinbase trend rules

- Not started yet.
