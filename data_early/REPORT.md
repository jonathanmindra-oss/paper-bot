# Paper-trading scoreboard

Updated 2026-12-06 23:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $56.26 (-43.7%) = cash $53.68 + open coins $2.58 (started $100.00)
- Closed trades: 71 | wins 17 | open 1
- Profit: -$42.89 | average win +$6.62 | average loss -$2.88
- Profit without the single best trade: -$55.53
- How trades ended: stop loss 54, take profit 17

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| HUWZbuhu | 12-06 22:55 | $3.43 | -24% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 03:25 | ALM | -$1.78 | stop loss (-49%) |
| 12-06 04:05 | inbox | +$3.96 | take profit (+120%) |
| 12-06 04:20 | pls | -$1.92 | stop loss (-51%) |
| 12-06 14:15 | Orion | +$5.06 | take profit (+148%) |
| 12-06 16:10 | FAIR | -$1.73 | stop loss (-44%) |
| 12-06 17:15 | ELEPHANT | +$3.95 | take profit (+110%) |
| 12-06 18:50 | abcdef | -$2.34 | stop loss (-58%) |
| 12-06 19:10 | CAT | -$2.52 | stop loss (-65%) |
| 12-06 19:45 | SCUM | -$1.96 | stop loss (-52%) |
| 12-06 22:30 | Cockroach | -$2.42 | stop loss (-67%) |

**Alert scorecard** (3164 FOMO alerts logged, 72 bought; 1031 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2893 | -16% | -30% | 26% | +41% | -17% |
| 6 hours | 2757 | -36% | -54% | 19% | -30% | -36% |
| 24 hours | 2402 | -41% | -73% | 13% | +15% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1110 | -14% | -22% | 27% |
| 1 hour | Not trending | 1783 | -17% | -38% | 25% |
| 1 hour | Graduated | 2306 | -10% | -18% | 30% |
| 1 hour | Still bonding | 587 | -39% | -100% | 11% |
| 6 hours | Trending | 1047 | -31% | -45% | 19% |
| 6 hours | Not trending | 1710 | -39% | -61% | 19% |
| 6 hours | Graduated | 2191 | -30% | -39% | 22% |
| 6 hours | Still bonding | 566 | -61% | -100% | 7% |
| 24 hours | Trending | 913 | -33% | -66% | 13% |
| 24 hours | Not trending | 1489 | -45% | -78% | 12% |
| 24 hours | Graduated | 1926 | -34% | -62% | 14% |
| 24 hours | Still bonding | 476 | -66% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1171 | -10% | -17% | 31% |
| 1 hour | Not copycat | 1722 | -20% | -43% | 22% |
| 6 hours | Copycat | 1119 | -30% | -36% | 23% |
| 6 hours | Not copycat | 1638 | -40% | -69% | 16% |
| 24 hours | Copycat | 1052 | -37% | -67% | 11% |
| 24 hours | Not copycat | 1350 | -44% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1031 | -17% | -35% | +1835% | -67% | -63% | -86% |
| skip: only … top traders still holding | 1007 | -39% | -68% | -54% | -82% | -53% | -88% |
| skip: top traders already selling | 801 | -21% | -41% | -47% | -66% | -61% | -81% |
| skip: coin is … min old | 569 | -6% | -10% | -13% | -24% | -23% | -53% |
| skip: market cap $… outside range | 330 | -4% | -2% | -7% | -5% | -21% | -16% |
| skip: liquidity only $… | 149 | +53% | -100% | -35% | -100% | -17% | -95% |
| skip: top traders only bought $… | 114 | -16% | -4% | -16% | -9% | -23% | -26% |
| skip: no DEX Screener price yet | 74 | - | - | - | - | - | - |
| skip: already holding it | 27 | +35% | -40% | -45% | -84% | +18% | -94% |
| skip: bought it recently | 9 | -47% | -46% | -74% | -80% | -87% | -92% |
| skip: already up …% since the alert | 6 | +29% | -58% | -80% | -81% | -92% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
