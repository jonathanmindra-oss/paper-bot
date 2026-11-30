# Paper-trading scoreboard

Updated 2026-11-30 16:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.35 (-21.3%) = cash $36.96 + open coins $2.39 (started $50.00)
- Closed trades: 7 | wins 2 | open 1
- Profit: -$10.68 | average win +$4.44 | average loss -$3.91
- Profit without the single best trade: -$15.67
- How trades ended: stop loss 5, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| FN∞ | 11-30 16:45 | $2.36 | +2% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |
| 11-30 04:55 | Peepleware | -$2.39 | stop loss (-51%) |
| 11-30 04:20 | Calloor | -$3.80 | stop loss (-82%) |
| 11-30 05:55 | NPC | +$3.88 | take profit (+102%) |
| 11-30 14:45 | fuck | -$4.35 | stop loss (-100%) |

**Alert scorecard** (768 FOMO alerts logged, 8 bought; 14 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 668 | -19% | -32% | 25% | -23% | -19% |
| 6 hours | 569 | -40% | -70% | 18% | -67% | -40% |
| 24 hours | 44 | -63% | -80% | 5% | -100% | -62% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 318 | -16% | -27% | 26% |
| 1 hour | Not trending | 347 | -23% | -39% | 24% |
| 1 hour | Graduated | 602 | -14% | -26% | 27% |
| 1 hour | Still bonding | 65 | -65% | -100% | 6% |
| 6 hours | Trending | 265 | -43% | -71% | 16% |
| 6 hours | Not trending | 300 | -37% | -70% | 20% |
| 6 hours | Graduated | 505 | -37% | -61% | 20% |
| 6 hours | Still bonding | 63 | -66% | -100% | 5% |
| 24 hours | Trending | 14 | -59% | -57% | 0% |
| 24 hours | Not trending | 27 | -64% | -81% | 7% |
| 24 hours | Graduated | 40 | -59% | -79% | 5% |
| 24 hours | Still bonding | 4 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 164 | +13% | -28% | 23% |
| 1 hour | Not copycat | 504 | -30% | -36% | 26% |
| 6 hours | Copycat | 135 | -18% | -74% | 18% |
| 6 hours | Not copycat | 434 | -47% | -69% | 18% |
| 24 hours | Copycat | 18 | -76% | -81% | 0% |
| 24 hours | Not copycat | 26 | -54% | -75% | 8% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 383 | -23% | -27% | -48% | -64% | -61% | -81% |
| skip: top traders already selling | 116 | -49% | -56% | -65% | -81% | -72% | -79% |
| skip: only … top traders still holding | 114 | +34% | -65% | +8% | -83% | -65% | -77% |
| skip: coin is … min old | 67 | -17% | -7% | -23% | -24% | +20% | +20% |
| skip: liquidity only $… | 36 | -74% | -100% | -90% | -100% | -73% | -95% |
| skip: market cap $… outside range | 18 | +18% | +17% | +20% | +8% | - | - |
| skip: top traders only bought $… | 18 | +32% | +1% | +40% | -10% | -59% | -59% |
| skip: no DEX Screener price yet | 12 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |

## Coinbase trend rules

- Not started yet.
