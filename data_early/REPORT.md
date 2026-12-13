# Paper-trading scoreboard

Updated 2026-12-13 02:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $32.36 (-67.6%) = cash $31.13 + open coins $1.23 (started $100.00)
- Closed trades: 162 | wins 42 | open 1
- Profit: -$66.87 | average win +$4.62 | average loss -$2.17
- Profit without the single best trade: -$79.51
- How trades ended: stop loss 119, take profit 41, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Bankpocalypse | 12-13 00:30 | $2.00 | -38% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-12 09:40 | SCORCH | -$1.65 | stop loss (-80%) |
| 12-12 16:10 | FAUCAT | +$2.63 | take profit (+136%) |
| 12-12 18:30 | Krillion | +$2.07 | take profit (+102%) |
| 12-12 19:20 | Eagle | -$1.72 | stop loss (-76%) |
| 12-12 19:25 | BLOXPAY | +$2.11 | take profit (+103%) |
| 12-12 20:25 | BINARY | -$1.26 | stop loss (-55%) |
| 12-12 19:45 | Reservoir | -$1.83 | stop loss (-80%) |
| 12-12 22:55 | GAS | -$1.36 | stop loss (-61%) |
| 12-12 22:35 | AUAI | -$0.98 | stop loss (-43%) |
| 12-12 23:30 | NWB | -$1.17 | stop loss (-56%) |

**Alert scorecard** (8151 FOMO alerts logged, 163 bought; 3062 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7376 | -22% | -30% | 25% | +15% | -23% |
| 6 hours | 7235 | -37% | -56% | 19% | -30% | -37% |
| 24 hours | 6794 | -42% | -74% | 13% | -20% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2919 | -14% | -21% | 28% |
| 1 hour | Not trending | 4453 | -28% | -41% | 24% |
| 1 hour | Graduated | 5749 | -12% | -18% | 30% |
| 1 hour | Still bonding | 1623 | -58% | -100% | 10% |
| 6 hours | Trending | 2859 | -31% | -47% | 20% |
| 6 hours | Not trending | 4372 | -41% | -64% | 18% |
| 6 hours | Graduated | 5635 | -29% | -42% | 22% |
| 6 hours | Still bonding | 1596 | -67% | -100% | 8% |
| 24 hours | Trending | 2697 | -36% | -69% | 14% |
| 24 hours | Not trending | 4093 | -46% | -78% | 12% |
| 24 hours | Graduated | 5290 | -35% | -64% | 15% |
| 24 hours | Still bonding | 1500 | -68% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2656 | -12% | -17% | 31% |
| 1 hour | Not copycat | 4720 | -28% | -40% | 22% |
| 6 hours | Copycat | 2598 | -27% | -41% | 23% |
| 6 hours | Not copycat | 4637 | -43% | -66% | 17% |
| 24 hours | Copycat | 2523 | -31% | -69% | 12% |
| 24 hours | Not copycat | 4271 | -49% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3062 | -18% | -33% | +551% | -67% | -46% | -85% |
| skip: only … top traders still holding | 2534 | -40% | -63% | -54% | -79% | -52% | -87% |
| skip: top traders already selling | 2261 | -26% | -41% | -42% | -69% | -54% | -82% |
| skip: coin is … min old | 1381 | -4% | -9% | -16% | -25% | -24% | -52% |
| skip: market cap $… outside range | 735 | -4% | -1% | -10% | -7% | -19% | -17% |
| skip: liquidity only $… | 411 | -25% | -100% | -46% | -100% | -48% | -100% |
| skip: top traders only bought $… | 288 | -22% | -6% | -23% | -10% | -29% | -32% |
| skip: no DEX Screener price yet | 282 | - | - | - | - | - | - |
| skip: already holding it | 54 | +27% | -32% | -44% | -76% | +5% | -89% |
| skip: already up …% since the alert | 17 | -14% | -51% | -78% | -84% | -88% | -93% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -86% | -95% |

## Coinbase trend rules

- Not started yet.
