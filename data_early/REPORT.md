# Paper-trading scoreboard

Updated 2026-12-06 20:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $59.53 (-40.5%) = cash $59.53 + open coins $0.00 (started $100.00)
- Closed trades: 70 | wins 17 | open 0
- Profit: -$40.47 | average win +$6.62 | average loss -$2.89
- Profit without the single best trade: -$53.11
- How trades ended: stop loss 53, take profit 17

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 03:10 | TEST | +$4.12 | take profit (+130%) |
| 12-06 03:25 | ALM | -$1.78 | stop loss (-49%) |
| 12-06 04:05 | inbox | +$3.96 | take profit (+120%) |
| 12-06 04:20 | pls | -$1.92 | stop loss (-51%) |
| 12-06 14:15 | Orion | +$5.06 | take profit (+148%) |
| 12-06 16:10 | FAIR | -$1.73 | stop loss (-44%) |
| 12-06 17:15 | ELEPHANT | +$3.95 | take profit (+110%) |
| 12-06 18:50 | abcdef | -$2.34 | stop loss (-58%) |
| 12-06 19:10 | CAT | -$2.52 | stop loss (-65%) |
| 12-06 19:45 | SCUM | -$1.96 | stop loss (-52%) |

**Alert scorecard** (3069 FOMO alerts logged, 70 bought; 974 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2818 | -17% | -31% | 25% | +41% | -19% |
| 6 hours | 2694 | -36% | -54% | 19% | -30% | -36% |
| 24 hours | 2317 | -40% | -72% | 13% | +17% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1077 | -16% | -24% | 26% |
| 1 hour | Not trending | 1741 | -18% | -38% | 24% |
| 1 hour | Graduated | 2246 | -11% | -19% | 29% |
| 1 hour | Still bonding | 572 | -40% | -100% | 10% |
| 6 hours | Trending | 1024 | -30% | -44% | 19% |
| 6 hours | Not trending | 1670 | -39% | -60% | 19% |
| 6 hours | Graduated | 2152 | -30% | -39% | 22% |
| 6 hours | Still bonding | 542 | -60% | -100% | 7% |
| 24 hours | Trending | 890 | -32% | -67% | 13% |
| 24 hours | Not trending | 1427 | -44% | -77% | 12% |
| 24 hours | Graduated | 1856 | -33% | -61% | 14% |
| 24 hours | Still bonding | 461 | -65% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1131 | -12% | -18% | 30% |
| 1 hour | Not copycat | 1687 | -20% | -44% | 22% |
| 6 hours | Copycat | 1115 | -30% | -36% | 23% |
| 6 hours | Not copycat | 1579 | -40% | -68% | 17% |
| 24 hours | Copycat | 1021 | -36% | -66% | 11% |
| 24 hours | Not copycat | 1296 | -43% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 976 | -40% | -69% | -54% | -81% | -52% | -87% |
| skip: under … FOMO traders | 974 | -17% | -34% | +1937% | -66% | -63% | -86% |
| skip: top traders already selling | 773 | -26% | -43% | -46% | -65% | -61% | -81% |
| skip: coin is … min old | 551 | -6% | -10% | -15% | -24% | -22% | -53% |
| skip: market cap $… outside range | 326 | -5% | -2% | -7% | -5% | -20% | -15% |
| skip: liquidity only $… | 142 | +57% | -100% | -33% | -100% | -15% | -95% |
| skip: top traders only bought $… | 113 | -15% | -4% | -15% | -9% | -26% | -28% |
| skip: no DEX Screener price yet | 72 | - | - | - | - | - | - |
| skip: already holding it | 26 | +35% | -40% | -43% | -82% | +18% | -94% |
| skip: bought it recently | 8 | -47% | -46% | -74% | -80% | -87% | -92% |
| skip: already up …% since the alert | 6 | +29% | -58% | -81% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
