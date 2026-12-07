# Paper-trading scoreboard

Updated 2026-12-07 05:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $58.22 (-41.8%) = cash $55.16 + open coins $3.06 (started $100.00)
- Closed trades: 73 | wins 18 | open 1
- Profit: -$41.32 | average win +$6.50 | average loss -$2.88
- Profit without the single best trade: -$53.96
- How trades ended: stop loss 55, take profit 18

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Singularity | 12-07 05:40 | $3.52 | -13% |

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

**Alert scorecard** (3453 FOMO alerts logged, 74 bought; 1132 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3161 | -16% | -31% | 25% | +46% | -18% |
| 6 hours | 2972 | -36% | -55% | 19% | -32% | -36% |
| 24 hours | 2597 | -42% | -73% | 12% | +9% | -44% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1230 | -14% | -23% | 27% |
| 1 hour | Not trending | 1931 | -18% | -38% | 25% |
| 1 hour | Graduated | 2500 | -9% | -18% | 30% |
| 1 hour | Still bonding | 661 | -44% | -100% | 10% |
| 6 hours | Trending | 1156 | -31% | -46% | 19% |
| 6 hours | Not trending | 1816 | -39% | -62% | 19% |
| 6 hours | Graduated | 2363 | -29% | -40% | 22% |
| 6 hours | Still bonding | 609 | -63% | -100% | 6% |
| 24 hours | Trending | 984 | -35% | -66% | 13% |
| 24 hours | Not trending | 1613 | -47% | -78% | 12% |
| 24 hours | Graduated | 2082 | -36% | -62% | 14% |
| 24 hours | Still bonding | 515 | -68% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1241 | -9% | -16% | 31% |
| 1 hour | Not copycat | 1920 | -21% | -45% | 22% |
| 6 hours | Copycat | 1191 | -29% | -37% | 23% |
| 6 hours | Not copycat | 1781 | -41% | -69% | 16% |
| 24 hours | Copycat | 1084 | -36% | -66% | 11% |
| 24 hours | Not copycat | 1513 | -46% | -79% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1132 | -19% | -36% | +1619% | -69% | -62% | -86% |
| skip: only … top traders still holding | 1094 | -38% | -67% | -54% | -81% | -56% | -88% |
| skip: top traders already selling | 896 | -24% | -44% | -45% | -68% | -60% | -80% |
| skip: coin is … min old | 621 | -5% | -10% | -15% | -25% | -25% | -53% |
| skip: market cap $… outside range | 349 | -4% | -2% | -4% | -5% | -22% | -16% |
| skip: liquidity only $… | 163 | +38% | -100% | -40% | -100% | -21% | -95% |
| skip: top traders only bought $… | 118 | -15% | -4% | -15% | -8% | -27% | -32% |
| skip: no DEX Screener price yet | 87 | - | - | - | - | - | - |
| skip: already holding it | 29 | +56% | -39% | -46% | -82% | +14% | -93% |
| skip: bought it recently | 9 | +4% | -44% | -55% | -76% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -80% | -81% | -92% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
