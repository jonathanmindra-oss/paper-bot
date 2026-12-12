# Paper-trading scoreboard

Updated 2026-12-12 22:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $37.90 (-62.1%) = cash $32.24 + open coins $5.66 (started $100.00)
- Closed trades: 159 | wins 42 | open 2
- Profit: -$63.36 | average win +$4.62 | average loss -$2.20
- Profit without the single best trade: -$76.00
- How trades ended: stop loss 116, take profit 41, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| GAS | 12-12 21:25 | $2.20 | -15% |
| AUAI | 12-12 22:20 | $2.20 | +74% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-12 02:15 | EMZMEQ | -$1.28 | stop loss (-63%) |
| 12-12 03:05 | bnbxrpsolanatron | +$2.72 | take profit (+141%) |
| 12-12 19:50 | BRUCE | +$2.07 | take profit (+105%) |
| 12-12 09:40 | SCORCH | -$1.65 | stop loss (-80%) |
| 12-12 16:10 | FAUCAT | +$2.63 | take profit (+136%) |
| 12-12 18:30 | Krillion | +$2.07 | take profit (+102%) |
| 12-12 19:20 | Eagle | -$1.72 | stop loss (-76%) |
| 12-12 19:25 | BLOXPAY | +$2.11 | take profit (+103%) |
| 12-12 20:25 | BINARY | -$1.26 | stop loss (-55%) |
| 12-12 19:45 | Reservoir | -$1.83 | stop loss (-80%) |

**Alert scorecard** (8022 FOMO alerts logged, 161 bought; 2999 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7265 | -22% | -30% | 25% | +16% | -23% |
| 6 hours | 7115 | -37% | -56% | 19% | -30% | -37% |
| 24 hours | 6619 | -42% | -74% | 13% | -18% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2876 | -14% | -20% | 28% |
| 1 hour | Not trending | 4385 | -28% | -40% | 24% |
| 1 hour | Graduated | 5661 | -12% | -18% | 30% |
| 1 hour | Still bonding | 1600 | -58% | -100% | 10% |
| 6 hours | Trending | 2810 | -31% | -45% | 20% |
| 6 hours | Not trending | 4301 | -41% | -64% | 18% |
| 6 hours | Graduated | 5540 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1571 | -66% | -100% | 8% |
| 24 hours | Trending | 2617 | -35% | -69% | 14% |
| 24 hours | Not trending | 3998 | -46% | -79% | 13% |
| 24 hours | Graduated | 5136 | -34% | -64% | 15% |
| 24 hours | Still bonding | 1479 | -68% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2617 | -11% | -17% | 31% |
| 1 hour | Not copycat | 4648 | -28% | -40% | 22% |
| 6 hours | Copycat | 2560 | -26% | -40% | 23% |
| 6 hours | Not copycat | 4555 | -43% | -66% | 17% |
| 24 hours | Copycat | 2487 | -31% | -69% | 12% |
| 24 hours | Not copycat | 4132 | -49% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2999 | -19% | -33% | +563% | -68% | -46% | -86% |
| skip: only … top traders still holding | 2497 | -40% | -64% | -54% | -79% | -52% | -87% |
| skip: top traders already selling | 2224 | -26% | -41% | -42% | -69% | -53% | -82% |
| skip: coin is … min old | 1360 | -4% | -9% | -15% | -24% | -24% | -53% |
| skip: market cap $… outside range | 724 | -4% | -1% | -10% | -7% | -19% | -18% |
| skip: liquidity only $… | 405 | -24% | -100% | -46% | -100% | -48% | -100% |
| skip: top traders only bought $… | 284 | -21% | -5% | -23% | -11% | -29% | -32% |
| skip: no DEX Screener price yet | 274 | - | - | - | - | - | - |
| skip: already holding it | 52 | +29% | -32% | -43% | -75% | +5% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 16 | -20% | -58% | -78% | -84% | -88% | -93% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -86% | -95% |

## Coinbase trend rules

- Not started yet.
