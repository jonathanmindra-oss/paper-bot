# Paper-trading scoreboard

Updated 2026-12-13 12:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $32.82 (-67.2%) = cash $31.01 + open coins $1.81 (started $100.00)
- Closed trades: 166 | wins 43 | open 1
- Profit: -$66.99 | average win +$4.57 | average loss -$2.14
- Profit without the single best trade: -$79.63
- How trades ended: stop loss 122, take profit 42, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| STAY | 12-13 12:40 | $2.00 | -9% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-12 19:25 | BLOXPAY | +$2.11 | take profit (+103%) |
| 12-12 20:25 | BINARY | -$1.26 | stop loss (-55%) |
| 12-12 19:45 | Reservoir | -$1.83 | stop loss (-80%) |
| 12-12 22:55 | GAS | -$1.36 | stop loss (-61%) |
| 12-12 22:35 | AUAI | -$0.98 | stop loss (-43%) |
| 12-12 23:30 | NWB | -$1.17 | stop loss (-56%) |
| 12-13 02:35 | Bankpocalypse | -$1.09 | stop loss (-53%) |
| 12-13 09:35 | Floor | -$0.84 | stop loss (-41%) |
| 12-13 10:40 | Linda | -$0.87 | stop loss (-42%) |
| 12-13 10:50 | BOUNCER | +$2.68 | take profit (+139%) |

**Alert scorecard** (8368 FOMO alerts logged, 167 bought; 3149 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7565 | -22% | -30% | 25% | +15% | -23% |
| 6 hours | 7516 | -37% | -56% | 19% | -29% | -38% |
| 24 hours | 7054 | -42% | -74% | 13% | -20% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3016 | -14% | -20% | 28% |
| 1 hour | Not trending | 4545 | -28% | -41% | 24% |
| 1 hour | Graduated | 5900 | -12% | -18% | 30% |
| 1 hour | Still bonding | 1661 | -58% | -100% | 10% |
| 6 hours | Trending | 2987 | -32% | -46% | 20% |
| 6 hours | Not trending | 4525 | -41% | -64% | 18% |
| 6 hours | Graduated | 5859 | -29% | -42% | 22% |
| 6 hours | Still bonding | 1653 | -66% | -100% | 8% |
| 24 hours | Trending | 2782 | -36% | -68% | 14% |
| 24 hours | Not trending | 4268 | -46% | -78% | 13% |
| 24 hours | Graduated | 5483 | -35% | -63% | 15% |
| 24 hours | Still bonding | 1567 | -69% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2712 | -12% | -17% | 31% |
| 1 hour | Not copycat | 4853 | -29% | -40% | 22% |
| 6 hours | Copycat | 2705 | -28% | -41% | 22% |
| 6 hours | Not copycat | 4811 | -43% | -66% | 17% |
| 24 hours | Copycat | 2555 | -31% | -68% | 12% |
| 24 hours | Not copycat | 4499 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3149 | -17% | -33% | +524% | -67% | -44% | -85% |
| skip: only … top traders still holding | 2598 | -40% | -63% | -54% | -79% | -52% | -86% |
| skip: top traders already selling | 2319 | -25% | -41% | -43% | -69% | -53% | -82% |
| skip: coin is … min old | 1414 | -4% | -9% | -17% | -26% | -23% | -51% |
| skip: market cap $… outside range | 749 | -4% | -1% | -10% | -6% | -19% | -17% |
| skip: liquidity only $… | 428 | -26% | -100% | -47% | -100% | -49% | -100% |
| skip: no DEX Screener price yet | 297 | - | - | - | - | - | - |
| skip: top traders only bought $… | 294 | -21% | -5% | -23% | -10% | -30% | -32% |
| skip: already holding it | 56 | +25% | -27% | -44% | -73% | +8% | -89% |
| skip: already up …% since the alert | 19 | -17% | -51% | -77% | -87% | -88% | -93% |
| skip: bought it recently | 19 | -16% | -41% | -53% | -63% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
