# Paper-trading scoreboard

Updated 2026-11-30 06:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $43.67 (-12.7%) = cash $43.67 + open coins $0.00 (started $50.00)
- Closed trades: 6 | wins 2 | open 0
- Profit: -$6.33 | average win +$4.44 | average loss -$3.80
- Profit without the single best trade: -$11.32
- How trades ended: stop loss 4, take profit 2

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |
| 11-30 04:55 | Peepleware | -$2.39 | stop loss (-51%) |
| 11-30 04:20 | Calloor | -$3.80 | stop loss (-82%) |
| 11-30 05:55 | NPC | +$3.88 | take profit (+102%) |

**Alert scorecard** (264 FOMO alerts logged, 6 bought; 266 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 238 | -2% | -32% | 25% | -8% | -2% |
| 6 hours | 169 | -13% | -62% | 21% | -97% | -12% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 81 | +0% | -19% | 27% |
| 1 hour | Not trending | 154 | -3% | -50% | 23% |
| 1 hour | Graduated | 187 | +13% | -19% | 29% |
| 1 hour | Still bonding | 50 | -55% | -100% | 8% |
| 6 hours | Trending | 58 | -14% | -55% | 16% |
| 6 hours | Not trending | 107 | -11% | -68% | 24% |
| 6 hours | Graduated | 135 | -2% | -45% | 24% |
| 6 hours | Still bonding | 33 | -55% | -100% | 6% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 78 | +58% | -20% | 23% |
| 1 hour | Not copycat | 160 | -31% | -45% | 26% |
| 6 hours | Copycat | 73 | +24% | -64% | 22% |
| 6 hours | Not copycat | 96 | -40% | -59% | 20% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 266 | -27% | -37% | -50% | -69% | - | - |
| skip: top traders already selling | 80 | -44% | -44% | -62% | -78% | - | - |
| skip: only … top traders still holding | 79 | +60% | -61% | +102% | -79% | - | - |
| skip: coin is … min old | 51 | -9% | -6% | -23% | -24% | - | - |
| skip: liquidity only $… | 27 | -79% | -100% | -84% | -100% | - | - |
| skip: top traders only bought $… | 9 | +48% | +3% | -5% | -12% | - | - |
| skip: market cap $… outside range | 7 | +19% | +2% | +33% | +14% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: already holding it | 2 | +47% | +47% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
