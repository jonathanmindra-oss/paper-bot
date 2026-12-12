# Paper-trading scoreboard

Updated 2026-12-12 19:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.46 (-60.5%) = cash $31.09 + open coins $8.37 (started $100.00)
- Closed trades: 156 | wins 41 | open 3
- Profit: -$62.34 | average win +$4.68 | average loss -$2.21
- Profit without the single best trade: -$74.98
- How trades ended: stop loss 114, take profit 40, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BRUCE | 12-12 03:35 | $2.05 | +98% |
| BINARY | 12-12 19:25 | $2.26 | -7% |
| Reservoir | 12-12 19:40 | $2.26 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-11 21:00 | METH | +$2.30 | take profit (+119%) |
| 12-11 23:20 | HASHCOVER | -$1.35 | stop loss (-62%) |
| 12-12 01:30 | SMH | -$1.90 | stop loss (-91%) |
| 12-12 02:15 | EMZMEQ | -$1.28 | stop loss (-63%) |
| 12-12 03:05 | bnbxrpsolanatron | +$2.72 | take profit (+141%) |
| 12-12 09:40 | SCORCH | -$1.65 | stop loss (-80%) |
| 12-12 16:10 | FAUCAT | +$2.63 | take profit (+136%) |
| 12-12 18:30 | Krillion | +$2.07 | take profit (+102%) |
| 12-12 19:20 | Eagle | -$1.72 | stop loss (-76%) |
| 12-12 19:25 | BLOXPAY | +$2.11 | take profit (+103%) |

**Alert scorecard** (7924 FOMO alerts logged, 159 bought; 2942 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7191 | -22% | -30% | 25% | +18% | -23% |
| 6 hours | 7059 | -37% | -56% | 19% | -31% | -37% |
| 24 hours | 6524 | -42% | -75% | 13% | -19% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2843 | -14% | -20% | 28% |
| 1 hour | Not trending | 4344 | -28% | -41% | 24% |
| 1 hour | Graduated | 5599 | -12% | -18% | 30% |
| 1 hour | Still bonding | 1588 | -58% | -100% | 10% |
| 6 hours | Trending | 2784 | -31% | -45% | 20% |
| 6 hours | Not trending | 4271 | -41% | -64% | 18% |
| 6 hours | Graduated | 5488 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1567 | -66% | -100% | 8% |
| 24 hours | Trending | 2584 | -35% | -69% | 14% |
| 24 hours | Not trending | 3936 | -46% | -79% | 12% |
| 24 hours | Graduated | 5052 | -34% | -64% | 15% |
| 24 hours | Still bonding | 1468 | -68% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2582 | -11% | -17% | 31% |
| 1 hour | Not copycat | 4609 | -28% | -40% | 22% |
| 6 hours | Copycat | 2556 | -26% | -40% | 23% |
| 6 hours | Not copycat | 4503 | -43% | -66% | 17% |
| 24 hours | Copycat | 2452 | -30% | -69% | 12% |
| 24 hours | Not copycat | 4072 | -49% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2942 | -19% | -33% | +575% | -68% | -46% | -85% |
| skip: only … top traders still holding | 2473 | -40% | -64% | -54% | -79% | -51% | -87% |
| skip: top traders already selling | 2202 | -25% | -41% | -42% | -69% | -53% | -82% |
| skip: coin is … min old | 1348 | -4% | -9% | -15% | -24% | -24% | -53% |
| skip: market cap $… outside range | 708 | -4% | -1% | -9% | -7% | -19% | -17% |
| skip: liquidity only $… | 405 | -24% | -100% | -46% | -100% | -48% | -100% |
| skip: top traders only bought $… | 279 | -21% | -6% | -23% | -10% | -29% | -32% |
| skip: no DEX Screener price yet | 257 | - | - | - | - | - | - |
| skip: already holding it | 52 | +30% | -34% | -43% | -75% | +5% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 16 | -20% | -58% | -78% | -84% | -88% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -86% | -95% |

## Coinbase trend rules

- Not started yet.
