# Paper-trading scoreboard

Updated 2026-12-07 23:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $59.56 (-40.4%) = cash $54.81 + open coins $4.75 (started $100.00)
- Closed trades: 86 | wins 22 | open 2
- Profit: -$38.09 | average win +$6.23 | average loss -$2.74
- Profit without the single best trade: -$50.73
- How trades ended: stop loss 64, take profit 22

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -33% |
| SATS | 12-07 21:15 | $3.63 | -32% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 14:20 | BASALT | -$2.15 | stop loss (-66%) |
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |
| 12-07 16:05 | Poppy | +$4.84 | take profit (+152%) |
| 12-07 17:10 | Thriller | -$1.82 | stop loss (-50%) |
| 12-07 20:00 | MIAOMIAO | +$6.01 | take profit (+179%) |
| 12-07 20:50 | 52iPuUUE | -$3.25 | stop loss (-85%) |
| 12-07 21:45 | PUPPE | -$1.93 | stop loss (-52%) |
| 12-07 22:15 | AXOLOTL | +$5.17 | take profit (+152%) |
| 12-07 23:00 | PERIJOVE | -$1.85 | stop loss (-47%) |

**Alert scorecard** (4045 FOMO alerts logged, 88 bought; 1315 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3696 | -18% | -31% | 25% | +37% | -19% |
| 6 hours | 3463 | -37% | -56% | 19% | -32% | -37% |
| 24 hours | 2938 | -39% | -74% | 13% | +0% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1453 | -13% | -22% | 27% |
| 1 hour | Not trending | 2243 | -21% | -40% | 24% |
| 1 hour | Graduated | 2900 | -10% | -18% | 30% |
| 1 hour | Still bonding | 796 | -49% | -100% | 10% |
| 6 hours | Trending | 1359 | -31% | -45% | 19% |
| 6 hours | Not trending | 2104 | -40% | -64% | 18% |
| 6 hours | Graduated | 2718 | -30% | -41% | 22% |
| 6 hours | Still bonding | 745 | -63% | -100% | 7% |
| 24 hours | Trending | 1137 | -29% | -66% | 14% |
| 24 hours | Not trending | 1801 | -45% | -79% | 12% |
| 24 hours | Graduated | 2338 | -33% | -63% | 15% |
| 24 hours | Still bonding | 600 | -59% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1474 | -8% | -16% | 32% |
| 1 hour | Not copycat | 2222 | -24% | -46% | 21% |
| 6 hours | Copycat | 1379 | -27% | -37% | 24% |
| 6 hours | Not copycat | 2084 | -44% | -70% | 15% |
| 24 hours | Copycat | 1182 | -30% | -66% | 12% |
| 24 hours | Not copycat | 1756 | -44% | -80% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1315 | -18% | -34% | +1360% | -69% | -59% | -87% |
| skip: only … top traders still holding | 1265 | -39% | -68% | -55% | -81% | -50% | -88% |
| skip: top traders already selling | 1100 | -24% | -43% | -45% | -71% | -52% | -82% |
| skip: coin is … min old | 737 | -5% | -10% | -16% | -25% | -27% | -53% |
| skip: market cap $… outside range | 371 | -3% | -2% | -4% | -3% | -14% | -14% |
| skip: liquidity only $… | 187 | +27% | -100% | -39% | -100% | -30% | -95% |
| skip: top traders only bought $… | 137 | -19% | -5% | -17% | -8% | -24% | -26% |
| skip: no DEX Screener price yet | 101 | - | - | - | - | - | - |
| skip: already holding it | 35 | +48% | -38% | -46% | -79% | +4% | -92% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -76% | -92% |
| skip: already up …% since the alert | 8 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
