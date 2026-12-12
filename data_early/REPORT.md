# Paper-trading scoreboard

Updated 2026-12-12 18:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $38.68 (-61.3%) = cash $35.22 + open coins $3.46 (started $100.00)
- Closed trades: 154 | wins 40 | open 1
- Profit: -$62.73 | average win +$4.74 | average loss -$2.21
- Profit without the single best trade: -$75.37
- How trades ended: stop loss 113, take profit 39, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BRUCE | 12-12 03:35 | $2.05 | +70% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-11 18:35 | Rent | -$1.70 | stop loss (-78%) |
| 12-11 19:25 | TENSO | -$1.27 | stop loss (-60%) |
| 12-11 21:00 | METH | +$2.30 | take profit (+119%) |
| 12-11 23:20 | HASHCOVER | -$1.35 | stop loss (-62%) |
| 12-12 01:30 | SMH | -$1.90 | stop loss (-91%) |
| 12-12 02:15 | EMZMEQ | -$1.28 | stop loss (-63%) |
| 12-12 03:05 | bnbxrpsolanatron | +$2.72 | take profit (+141%) |
| 12-12 09:40 | SCORCH | -$1.65 | stop loss (-80%) |
| 12-12 16:10 | FAUCAT | +$2.63 | take profit (+136%) |
| 12-12 18:30 | Krillion | +$2.07 | take profit (+102%) |

**Alert scorecard** (7882 FOMO alerts logged, 155 bought; 2921 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7153 | -22% | -30% | 25% | +18% | -23% |
| 6 hours | 7048 | -37% | -56% | 19% | -31% | -37% |
| 24 hours | 6476 | -42% | -75% | 13% | -19% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2826 | -14% | -20% | 28% |
| 1 hour | Not trending | 4323 | -27% | -40% | 24% |
| 1 hour | Graduated | 5566 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1583 | -57% | -100% | 10% |
| 6 hours | Trending | 2779 | -31% | -46% | 20% |
| 6 hours | Not trending | 4265 | -41% | -64% | 18% |
| 6 hours | Graduated | 5478 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1566 | -66% | -100% | 8% |
| 24 hours | Trending | 2576 | -35% | -69% | 14% |
| 24 hours | Not trending | 3896 | -46% | -79% | 13% |
| 24 hours | Graduated | 5014 | -34% | -64% | 15% |
| 24 hours | Still bonding | 1458 | -68% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2563 | -11% | -17% | 31% |
| 1 hour | Not copycat | 4590 | -28% | -40% | 22% |
| 6 hours | Copycat | 2553 | -26% | -40% | 23% |
| 6 hours | Not copycat | 4495 | -43% | -66% | 17% |
| 24 hours | Copycat | 2437 | -30% | -69% | 12% |
| 24 hours | Not copycat | 4039 | -49% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2921 | -19% | -33% | +577% | -68% | -46% | -85% |
| skip: only … top traders still holding | 2458 | -40% | -64% | -54% | -79% | -51% | -87% |
| skip: top traders already selling | 2190 | -25% | -41% | -42% | -68% | -53% | -82% |
| skip: coin is … min old | 1347 | -4% | -8% | -15% | -24% | -24% | -53% |
| skip: market cap $… outside range | 704 | -4% | -1% | -9% | -7% | -19% | -16% |
| skip: liquidity only $… | 404 | -24% | -100% | -46% | -100% | -47% | -100% |
| skip: top traders only bought $… | 279 | -21% | -5% | -23% | -10% | -30% | -32% |
| skip: no DEX Screener price yet | 253 | - | - | - | - | - | - |
| skip: already holding it | 51 | +30% | -34% | -43% | -75% | +5% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 16 | -20% | -58% | -78% | -84% | -88% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -86% | -95% |

## Coinbase trend rules

- Not started yet.
