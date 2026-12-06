# Paper-trading scoreboard

Updated 2026-12-06 19:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $63.88 (-36.1%) = cash $57.80 + open coins $6.08 (started $100.00)
- Closed trades: 69 | wins 17 | open 1
- Profit: -$38.51 | average win +$6.62 | average loss -$2.90
- Profit without the single best trade: -$51.15
- How trades ended: stop loss 52, take profit 17

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SCUM | 12-06 19:25 | $3.69 | +66% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 02:05 | CHUCHU | -$1.47 | stop loss (-43%) |
| 12-06 03:10 | TEST | +$4.12 | take profit (+130%) |
| 12-06 03:25 | ALM | -$1.78 | stop loss (-49%) |
| 12-06 04:05 | inbox | +$3.96 | take profit (+120%) |
| 12-06 04:20 | pls | -$1.92 | stop loss (-51%) |
| 12-06 14:15 | Orion | +$5.06 | take profit (+148%) |
| 12-06 16:10 | FAIR | -$1.73 | stop loss (-44%) |
| 12-06 17:15 | ELEPHANT | +$3.95 | take profit (+110%) |
| 12-06 18:50 | abcdef | -$2.34 | stop loss (-58%) |
| 12-06 19:10 | CAT | -$2.52 | stop loss (-65%) |

**Alert scorecard** (3043 FOMO alerts logged, 70 bought; 966 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2794 | -17% | -31% | 25% | +45% | -19% |
| 6 hours | 2677 | -36% | -54% | 19% | -30% | -36% |
| 24 hours | 2277 | -39% | -71% | 13% | +22% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1068 | -16% | -24% | 26% |
| 1 hour | Not trending | 1726 | -18% | -38% | 24% |
| 1 hour | Graduated | 2223 | -11% | -19% | 29% |
| 1 hour | Still bonding | 571 | -40% | -100% | 10% |
| 6 hours | Trending | 1017 | -31% | -44% | 19% |
| 6 hours | Not trending | 1660 | -39% | -60% | 20% |
| 6 hours | Graduated | 2137 | -30% | -39% | 22% |
| 6 hours | Still bonding | 540 | -60% | -100% | 7% |
| 24 hours | Trending | 873 | -32% | -66% | 13% |
| 24 hours | Not trending | 1404 | -43% | -76% | 13% |
| 24 hours | Graduated | 1826 | -33% | -60% | 14% |
| 24 hours | Still bonding | 451 | -65% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1121 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1673 | -20% | -45% | 22% |
| 6 hours | Copycat | 1114 | -30% | -36% | 23% |
| 6 hours | Not copycat | 1563 | -40% | -69% | 16% |
| 24 hours | Copycat | 1008 | -35% | -66% | 11% |
| 24 hours | Not copycat | 1269 | -42% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 972 | -40% | -69% | -54% | -81% | -52% | -87% |
| skip: under … FOMO traders | 966 | -16% | -33% | +1956% | -65% | -64% | -86% |
| skip: top traders already selling | 759 | -25% | -43% | -47% | -65% | -60% | -80% |
| skip: coin is … min old | 549 | -6% | -10% | -15% | -24% | -21% | -52% |
| skip: market cap $… outside range | 323 | -5% | -3% | -7% | -5% | -20% | -15% |
| skip: liquidity only $… | 142 | +58% | -100% | -33% | -100% | -14% | -95% |
| skip: top traders only bought $… | 113 | -16% | -4% | -16% | -9% | -25% | -27% |
| skip: no DEX Screener price yet | 69 | - | - | - | - | - | - |
| skip: already holding it | 26 | +37% | -41% | -43% | -82% | +18% | -94% |
| skip: bought it recently | 8 | -47% | -46% | -74% | -80% | -87% | -92% |
| skip: already up …% since the alert | 6 | +29% | -58% | -81% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
