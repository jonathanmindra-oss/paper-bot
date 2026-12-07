# Paper-trading scoreboard

Updated 2026-12-07 02:05 UTC. Fake money only.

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

**Alert scorecard** (3322 FOMO alerts logged, 73 bought; 1085 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3035 | -16% | -31% | 26% | +46% | -17% |
| 6 hours | 2832 | -37% | -55% | 19% | -34% | -37% |
| 24 hours | 2490 | -42% | -73% | 12% | +11% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1184 | -13% | -23% | 27% |
| 1 hour | Not trending | 1851 | -17% | -39% | 25% |
| 1 hour | Graduated | 2413 | -9% | -19% | 30% |
| 1 hour | Still bonding | 622 | -42% | -100% | 10% |
| 6 hours | Trending | 1084 | -32% | -46% | 18% |
| 6 hours | Not trending | 1748 | -40% | -61% | 19% |
| 6 hours | Graduated | 2260 | -31% | -40% | 22% |
| 6 hours | Still bonding | 572 | -62% | -100% | 6% |
| 24 hours | Trending | 940 | -34% | -66% | 13% |
| 24 hours | Not trending | 1550 | -46% | -79% | 12% |
| 24 hours | Graduated | 1990 | -35% | -62% | 14% |
| 24 hours | Still bonding | 500 | -68% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1204 | -9% | -17% | 31% |
| 1 hour | Not copycat | 1831 | -20% | -44% | 22% |
| 6 hours | Copycat | 1137 | -31% | -37% | 23% |
| 6 hours | Not copycat | 1695 | -41% | -70% | 16% |
| 24 hours | Copycat | 1064 | -37% | -67% | 11% |
| 24 hours | Not copycat | 1426 | -45% | -79% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1085 | -19% | -37% | +1744% | -68% | -63% | -86% |
| skip: only … top traders still holding | 1052 | -38% | -68% | -54% | -81% | -55% | -88% |
| skip: top traders already selling | 862 | -22% | -42% | -49% | -68% | -61% | -80% |
| skip: coin is … min old | 598 | -6% | -11% | -14% | -24% | -24% | -53% |
| skip: market cap $… outside range | 336 | -4% | -2% | -6% | -5% | -21% | -16% |
| skip: liquidity only $… | 155 | +44% | -100% | -37% | -100% | -19% | -95% |
| skip: top traders only bought $… | 114 | -16% | -4% | -15% | -8% | -23% | -27% |
| skip: no DEX Screener price yet | 82 | - | - | - | - | - | - |
| skip: already holding it | 28 | +56% | -39% | -47% | -85% | +18% | -94% |
| skip: bought it recently | 9 | +4% | -44% | -74% | -80% | -87% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -80% | -81% | -92% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
