# Paper-trading scoreboard

Updated 2026-12-07 05:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $58.68 (-41.3%) = cash $58.68 + open coins $0.00 (started $100.00)
- Closed trades: 73 | wins 18 | open 0
- Profit: -$41.32 | average win +$6.50 | average loss -$2.88
- Profit without the single best trade: -$53.96
- How trades ended: stop loss 55, take profit 18

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 04:20 | pls | -$1.92 | stop loss (-51%) |
| 12-06 14:15 | Orion | +$5.06 | take profit (+148%) |
| 12-06 16:10 | FAIR | -$1.73 | stop loss (-44%) |
| 12-06 17:15 | ELEPHANT | +$3.95 | take profit (+110%) |
| 12-06 18:50 | abcdef | -$2.34 | stop loss (-58%) |
| 12-06 19:10 | CAT | -$2.52 | stop loss (-65%) |
| 12-06 19:45 | SCUM | -$1.96 | stop loss (-52%) |
| 12-06 22:30 | Cockroach | -$2.42 | stop loss (-67%) |
| 12-06 23:35 | HUWZbuhu | +$4.37 | take profit (+132%) |
| 12-07 00:40 | 👍 | -$2.80 | stop loss (-75%) |

**Alert scorecard** (3441 FOMO alerts logged, 73 bought; 1126 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3156 | -16% | -31% | 26% | +46% | -18% |
| 6 hours | 2943 | -36% | -55% | 19% | -32% | -36% |
| 24 hours | 2595 | -42% | -73% | 12% | +9% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1228 | -14% | -23% | 27% |
| 1 hour | Not trending | 1928 | -18% | -38% | 25% |
| 1 hour | Graduated | 2499 | -9% | -18% | 30% |
| 1 hour | Still bonding | 657 | -44% | -100% | 10% |
| 6 hours | Trending | 1139 | -31% | -47% | 19% |
| 6 hours | Not trending | 1804 | -39% | -62% | 19% |
| 6 hours | Graduated | 2342 | -29% | -40% | 22% |
| 6 hours | Still bonding | 601 | -63% | -100% | 6% |
| 24 hours | Trending | 984 | -35% | -66% | 13% |
| 24 hours | Not trending | 1611 | -47% | -78% | 12% |
| 24 hours | Graduated | 2080 | -36% | -62% | 14% |
| 24 hours | Still bonding | 515 | -68% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1238 | -9% | -16% | 32% |
| 1 hour | Not copycat | 1918 | -21% | -45% | 22% |
| 6 hours | Copycat | 1183 | -29% | -37% | 23% |
| 6 hours | Not copycat | 1760 | -41% | -69% | 16% |
| 24 hours | Copycat | 1084 | -36% | -66% | 11% |
| 24 hours | Not copycat | 1511 | -46% | -79% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1126 | -19% | -36% | +1632% | -69% | -62% | -86% |
| skip: only … top traders still holding | 1089 | -38% | -67% | -54% | -81% | -56% | -88% |
| skip: top traders already selling | 896 | -23% | -43% | -45% | -69% | -60% | -80% |
| skip: coin is … min old | 618 | -5% | -10% | -15% | -25% | -25% | -53% |
| skip: market cap $… outside range | 348 | -4% | -2% | -4% | -5% | -22% | -16% |
| skip: liquidity only $… | 162 | +38% | -100% | -40% | -100% | -21% | -95% |
| skip: top traders only bought $… | 118 | -16% | -4% | -15% | -8% | -27% | -32% |
| skip: no DEX Screener price yet | 87 | - | - | - | - | - | - |
| skip: already holding it | 28 | +56% | -39% | -46% | -82% | +14% | -93% |
| skip: bought it recently | 9 | +4% | -44% | -55% | -76% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -80% | -81% | -92% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
