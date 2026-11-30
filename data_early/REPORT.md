# Paper-trading scoreboard

Updated 2026-11-30 16:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.54 (-16.9%) = cash $36.96 + open coins $4.58 (started $50.00)
- Closed trades: 7 | wins 2 | open 1
- Profit: -$10.68 | average win +$4.44 | average loss -$3.91
- Profit without the single best trade: -$15.67
- How trades ended: stop loss 5, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| FN∞ | 11-30 16:45 | $2.36 | +95% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |
| 11-30 04:55 | Peepleware | -$2.39 | stop loss (-51%) |
| 11-30 04:20 | Calloor | -$3.80 | stop loss (-82%) |
| 11-30 05:55 | NPC | +$3.88 | take profit (+102%) |
| 11-30 14:45 | fuck | -$4.35 | stop loss (-100%) |

**Alert scorecard** (762 FOMO alerts logged, 8 bought; 13 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 663 | -19% | -32% | 25% | -23% | -19% |
| 6 hours | 568 | -40% | -70% | 18% | -67% | -40% |
| 24 hours | 42 | -62% | -80% | 5% | -100% | -61% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 317 | -16% | -27% | 26% |
| 1 hour | Not trending | 343 | -23% | -40% | 23% |
| 1 hour | Graduated | 597 | -14% | -27% | 27% |
| 1 hour | Still bonding | 65 | -65% | -100% | 6% |
| 6 hours | Trending | 265 | -43% | -71% | 16% |
| 6 hours | Not trending | 299 | -37% | -70% | 20% |
| 6 hours | Graduated | 504 | -37% | -61% | 20% |
| 6 hours | Still bonding | 63 | -66% | -100% | 5% |
| 24 hours | Trending | 13 | -56% | -46% | 0% |
| 24 hours | Not trending | 26 | -63% | -81% | 8% |
| 24 hours | Graduated | 38 | -58% | -79% | 5% |
| 24 hours | Still bonding | 4 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 160 | +14% | -28% | 22% |
| 1 hour | Not copycat | 503 | -30% | -36% | 26% |
| 6 hours | Copycat | 134 | -18% | -73% | 18% |
| 6 hours | Not copycat | 434 | -47% | -69% | 18% |
| 24 hours | Copycat | 17 | -75% | -81% | 0% |
| 24 hours | Not copycat | 25 | -52% | -71% | 8% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 382 | -24% | -27% | -48% | -63% | -58% | -79% |
| skip: top traders already selling | 114 | -49% | -56% | -65% | -81% | -72% | -79% |
| skip: only … top traders still holding | 112 | +36% | -65% | +8% | -83% | -65% | -77% |
| skip: coin is … min old | 67 | -17% | -7% | -23% | -24% | +20% | +20% |
| skip: liquidity only $… | 35 | -76% | -100% | -90% | -100% | -73% | -95% |
| skip: market cap $… outside range | 18 | +18% | +17% | +20% | +8% | - | - |
| skip: top traders only bought $… | 17 | +32% | +1% | +40% | -10% | -59% | -59% |
| skip: no DEX Screener price yet | 12 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |

## Coinbase trend rules

- Not started yet.
