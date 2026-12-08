# Paper-trading scoreboard

Updated 2026-12-08 04:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $63.94 (-36.1%) = cash $57.93 + open coins $6.01 (started $100.00)
- Closed trades: 90 | wins 24 | open 2
- Profit: -$34.68 | average win +$6.03 | average loss -$2.72
- Profit without the single best trade: -$47.32
- How trades ended: stop loss 66, take profit 24

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -23% |
| T37 | 12-08 04:20 | $3.92 | -14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 17:10 | Thriller | -$1.82 | stop loss (-50%) |
| 12-07 20:00 | MIAOMIAO | +$6.01 | take profit (+179%) |
| 12-07 20:50 | 52iPuUUE | -$3.25 | stop loss (-85%) |
| 12-07 23:25 | SATS | -$1.57 | stop loss (-42%) |
| 12-07 21:45 | PUPPE | -$1.93 | stop loss (-52%) |
| 12-07 22:15 | AXOLOTL | +$5.17 | take profit (+152%) |
| 12-07 23:00 | PERIJOVE | -$1.85 | stop loss (-47%) |
| 12-08 02:30 | XStrategy | +$3.64 | take profit (+105%) |
| 12-08 01:50 | ballhog | +$3.89 | take profit (+112%) |
| 12-08 02:00 | CALLHOUSE | -$2.55 | stop loss (-65%) |

**Alert scorecard** (4209 FOMO alerts logged, 92 bought; 1403 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3887 | -18% | -31% | 25% | +34% | -20% |
| 6 hours | 3706 | -37% | -56% | 19% | -34% | -37% |
| 24 hours | 3158 | -39% | -74% | 13% | +1% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1540 | -14% | -22% | 27% |
| 1 hour | Not trending | 2347 | -21% | -40% | 24% |
| 1 hour | Graduated | 3056 | -10% | -19% | 29% |
| 1 hour | Still bonding | 831 | -49% | -100% | 10% |
| 6 hours | Trending | 1458 | -31% | -46% | 19% |
| 6 hours | Not trending | 2248 | -41% | -65% | 19% |
| 6 hours | Graduated | 2908 | -29% | -41% | 22% |
| 6 hours | Still bonding | 798 | -65% | -100% | 7% |
| 24 hours | Trending | 1230 | -30% | -67% | 14% |
| 24 hours | Not trending | 1928 | -44% | -79% | 12% |
| 24 hours | Graduated | 2499 | -33% | -63% | 15% |
| 24 hours | Still bonding | 659 | -61% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1544 | -9% | -17% | 31% |
| 1 hour | Not copycat | 2343 | -25% | -45% | 21% |
| 6 hours | Copycat | 1477 | -26% | -37% | 25% |
| 6 hours | Not copycat | 2229 | -44% | -71% | 15% |
| 24 hours | Copycat | 1240 | -30% | -67% | 12% |
| 24 hours | Not copycat | 1918 | -44% | -80% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1403 | -19% | -34% | +1284% | -69% | -60% | -87% |
| skip: only … top traders still holding | 1320 | -38% | -66% | -55% | -81% | -48% | -88% |
| skip: top traders already selling | 1147 | -24% | -43% | -44% | -71% | -53% | -82% |
| skip: coin is … min old | 762 | -6% | -10% | -16% | -25% | -26% | -54% |
| skip: market cap $… outside range | 387 | -3% | -1% | -5% | -3% | -14% | -13% |
| skip: liquidity only $… | 195 | +19% | -100% | -42% | -100% | -33% | -100% |
| skip: top traders only bought $… | 139 | -18% | -5% | -19% | -10% | -24% | -26% |
| skip: no DEX Screener price yet | 103 | - | - | - | - | - | - |
| skip: already holding it | 37 | +47% | -28% | -48% | -79% | +4% | -92% |
| skip: bought it recently | 13 | -10% | -44% | -55% | -75% | -76% | -92% |
| skip: already up …% since the alert | 8 | +10% | -58% | -82% | -87% | -91% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
