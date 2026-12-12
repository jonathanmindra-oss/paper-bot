# Paper-trading scoreboard

Updated 2026-12-12 06:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $34.48 (-65.5%) = cash $32.17 + open coins $2.31 (started $100.00)
- Closed trades: 151 | wins 38 | open 1
- Profit: -$65.78 | average win +$4.87 | average loss -$2.22
- Profit without the single best trade: -$78.42
- How trades ended: stop loss 112, take profit 37, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BRUCE | 12-12 03:35 | $2.05 | +13% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-11 05:05 | keith | -$1.01 | stop loss (-44%) |
| 12-11 13:50 | LIMINAL | -$1.31 | stop loss (-59%) |
| 12-11 17:00 | BfYb7sdw | +$2.17 | take profit (+110%) |
| 12-11 18:35 | Rent | -$1.70 | stop loss (-78%) |
| 12-11 19:25 | TENSO | -$1.27 | stop loss (-60%) |
| 12-11 21:00 | METH | +$2.30 | take profit (+119%) |
| 12-11 23:20 | HASHCOVER | -$1.35 | stop loss (-62%) |
| 12-12 01:30 | SMH | -$1.90 | stop loss (-91%) |
| 12-12 02:15 | EMZMEQ | -$1.28 | stop loss (-63%) |
| 12-12 03:05 | bnbxrpsolanatron | +$2.72 | take profit (+141%) |

**Alert scorecard** (7492 FOMO alerts logged, 152 bought; 2743 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 6838 | -22% | -29% | 26% | +17% | -22% |
| 6 hours | 6703 | -37% | -55% | 19% | -30% | -37% |
| 24 hours | 6027 | -40% | -75% | 14% | -19% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2710 | -13% | -20% | 28% |
| 1 hour | Not trending | 4124 | -27% | -40% | 24% |
| 1 hour | Graduated | 5327 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1507 | -56% | -100% | 10% |
| 6 hours | Trending | 2667 | -31% | -46% | 20% |
| 6 hours | Not trending | 4032 | -41% | -63% | 18% |
| 6 hours | Graduated | 5212 | -29% | -41% | 22% |
| 6 hours | Still bonding | 1487 | -65% | -100% | 8% |
| 24 hours | Trending | 2376 | -33% | -68% | 14% |
| 24 hours | Not trending | 3647 | -45% | -79% | 13% |
| 24 hours | Graduated | 4664 | -32% | -64% | 16% |
| 24 hours | Still bonding | 1359 | -66% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2523 | -11% | -17% | 31% |
| 1 hour | Not copycat | 4315 | -28% | -41% | 22% |
| 6 hours | Copycat | 2505 | -26% | -40% | 23% |
| 6 hours | Not copycat | 4198 | -43% | -66% | 16% |
| 24 hours | Copycat | 2205 | -27% | -70% | 14% |
| 24 hours | Not copycat | 3822 | -48% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2743 | -20% | -33% | +615% | -68% | -44% | -85% |
| skip: only … top traders still holding | 2303 | -40% | -64% | -54% | -79% | -50% | -87% |
| skip: top traders already selling | 2113 | -25% | -41% | -42% | -68% | -51% | -82% |
| skip: coin is … min old | 1282 | -4% | -9% | -15% | -25% | -22% | -52% |
| skip: market cap $… outside range | 669 | -4% | -1% | -9% | -7% | -18% | -13% |
| skip: liquidity only $… | 389 | -21% | -100% | -44% | -100% | -45% | -100% |
| skip: top traders only bought $… | 262 | -19% | -5% | -21% | -9% | -28% | -29% |
| skip: no DEX Screener price yet | 230 | - | - | - | - | - | - |
| skip: already holding it | 51 | +30% | -34% | -45% | -76% | +6% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 16 | -20% | -58% | -78% | -84% | -88% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -89% | -90% | -86% | -95% |

## Coinbase trend rules

- Not started yet.
