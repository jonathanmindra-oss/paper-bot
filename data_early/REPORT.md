# Paper-trading scoreboard

Updated 2026-12-12 13:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $34.00 (-66.0%) = cash $30.52 + open coins $3.48 (started $100.00)
- Closed trades: 152 | wins 38 | open 1
- Profit: -$67.43 | average win +$4.87 | average loss -$2.21
- Profit without the single best trade: -$80.07
- How trades ended: stop loss 113, take profit 37, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BRUCE | 12-12 03:35 | $2.05 | +70% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-11 13:50 | LIMINAL | -$1.31 | stop loss (-59%) |
| 12-11 17:00 | BfYb7sdw | +$2.17 | take profit (+110%) |
| 12-11 18:35 | Rent | -$1.70 | stop loss (-78%) |
| 12-11 19:25 | TENSO | -$1.27 | stop loss (-60%) |
| 12-11 21:00 | METH | +$2.30 | take profit (+119%) |
| 12-11 23:20 | HASHCOVER | -$1.35 | stop loss (-62%) |
| 12-12 01:30 | SMH | -$1.90 | stop loss (-91%) |
| 12-12 02:15 | EMZMEQ | -$1.28 | stop loss (-63%) |
| 12-12 03:05 | bnbxrpsolanatron | +$2.72 | take profit (+141%) |
| 12-12 09:40 | SCORCH | -$1.65 | stop loss (-80%) |

**Alert scorecard** (7730 FOMO alerts logged, 153 bought; 2841 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7054 | -22% | -30% | 25% | +16% | -23% |
| 6 hours | 6913 | -37% | -55% | 19% | -31% | -37% |
| 24 hours | 6272 | -41% | -75% | 13% | -19% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2782 | -14% | -20% | 28% |
| 1 hour | Not trending | 4268 | -27% | -40% | 24% |
| 1 hour | Graduated | 5483 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1567 | -57% | -100% | 10% |
| 6 hours | Trending | 2741 | -31% | -46% | 20% |
| 6 hours | Not trending | 4168 | -41% | -63% | 18% |
| 6 hours | Graduated | 5390 | -29% | -41% | 22% |
| 6 hours | Still bonding | 1519 | -66% | -100% | 8% |
| 24 hours | Trending | 2491 | -34% | -69% | 14% |
| 24 hours | Not trending | 3777 | -45% | -79% | 13% |
| 24 hours | Graduated | 4865 | -34% | -65% | 15% |
| 24 hours | Still bonding | 1403 | -67% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2555 | -11% | -17% | 31% |
| 1 hour | Not copycat | 4499 | -28% | -41% | 22% |
| 6 hours | Copycat | 2529 | -26% | -40% | 23% |
| 6 hours | Not copycat | 4384 | -43% | -66% | 17% |
| 24 hours | Copycat | 2357 | -29% | -70% | 13% |
| 24 hours | Not copycat | 3915 | -48% | -79% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2841 | -19% | -33% | +588% | -67% | -45% | -85% |
| skip: only … top traders still holding | 2408 | -40% | -64% | -54% | -79% | -50% | -87% |
| skip: top traders already selling | 2161 | -25% | -41% | -41% | -68% | -53% | -82% |
| skip: coin is … min old | 1313 | -4% | -8% | -15% | -25% | -23% | -53% |
| skip: market cap $… outside range | 684 | -4% | -1% | -9% | -7% | -19% | -16% |
| skip: liquidity only $… | 398 | -23% | -100% | -44% | -100% | -46% | -100% |
| skip: top traders only bought $… | 276 | -21% | -5% | -23% | -9% | -29% | -32% |
| skip: no DEX Screener price yet | 245 | - | - | - | - | - | - |
| skip: already holding it | 51 | +30% | -34% | -43% | -75% | +6% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 16 | -20% | -58% | -78% | -84% | -88% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -86% | -95% |

## Coinbase trend rules

- Not started yet.
