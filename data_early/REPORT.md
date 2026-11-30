# Paper-trading scoreboard

Updated 2026-11-30 19:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $36.82 (-26.4%) = cash $34.64 + open coins $2.18 (started $50.00)
- Closed trades: 9 | wins 2 | open 1
- Profit: -$13.15 | average win +$4.44 | average loss -$3.15
- Profit without the single best trade: -$18.14
- How trades ended: stop loss 7, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Arrow | 11-30 19:50 | $2.21 | -1% |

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
| 11-30 19:40 | coin | -$1.17 | stop loss (-50%) |

**Alert scorecard** (899 FOMO alerts logged, 10 bought; 59 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 797 | -26% | -37% | 23% | -33% | -26% |
| 6 hours | 615 | -43% | -75% | 17% | -67% | -43% |
| 24 hours | 174 | -45% | -77% | 15% | -97% | -45% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 362 | -20% | -32% | 24% |
| 1 hour | Not trending | 432 | -30% | -44% | 22% |
| 1 hour | Graduated | 682 | -17% | -27% | 27% |
| 1 hour | Still bonding | 114 | -78% | -100% | 4% |
| 6 hours | Trending | 286 | -46% | -76% | 15% |
| 6 hours | Not trending | 325 | -41% | -75% | 19% |
| 6 hours | Graduated | 550 | -41% | -69% | 18% |
| 6 hours | Still bonding | 64 | -66% | -100% | 5% |
| 24 hours | Trending | 65 | -56% | -75% | 6% |
| 24 hours | Not trending | 106 | -38% | -79% | 21% |
| 24 hours | Graduated | 152 | -42% | -72% | 16% |
| 24 hours | Still bonding | 22 | -69% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 211 | +0% | -29% | 23% |
| 1 hour | Not copycat | 586 | -35% | -42% | 24% |
| 6 hours | Copycat | 138 | -20% | -75% | 17% |
| 6 hours | Not copycat | 477 | -50% | -75% | 17% |
| 24 hours | Copycat | 57 | -24% | -77% | 16% |
| 24 hours | Not copycat | 117 | -56% | -78% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 428 | -25% | -31% | -52% | -72% | -56% | -81% |
| skip: top traders already selling | 158 | -56% | -65% | -65% | -81% | -74% | -81% |
| skip: only … top traders still holding | 146 | +6% | -70% | +6% | -84% | +29% | -70% |
| skip: coin is … min old | 70 | -15% | -6% | -33% | -27% | -42% | -58% |
| skip: liquidity only $… | 51 | -77% | -100% | -83% | -100% | -79% | -100% |
| skip: top traders only bought $… | 31 | -32% | -12% | +40% | -10% | -32% | -52% |
| skip: no DEX Screener price yet | 28 | - | - | - | - | - | - |
| skip: market cap $… outside range | 25 | +13% | +17% | +20% | +8% | +69% | +28% |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |
| skip: big-name copycat (…) | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
