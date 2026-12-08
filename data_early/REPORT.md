# Paper-trading scoreboard

Updated 2026-12-08 01:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $59.63 (-40.4%) = cash $49.63 + open coins $10.00 (started $100.00)
- Closed trades: 87 | wins 22 | open 3
- Profit: -$39.66 | average win +$6.23 | average loss -$2.72
- Profit without the single best trade: -$52.30
- How trades ended: stop loss 65, take profit 22

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -16% |
| XStrategy | 12-08 00:30 | $3.62 | -2% |
| ballhog | 12-08 01:45 | $3.62 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |
| 12-07 16:05 | Poppy | +$4.84 | take profit (+152%) |
| 12-07 17:10 | Thriller | -$1.82 | stop loss (-50%) |
| 12-07 20:00 | MIAOMIAO | +$6.01 | take profit (+179%) |
| 12-07 20:50 | 52iPuUUE | -$3.25 | stop loss (-85%) |
| 12-07 23:25 | SATS | -$1.57 | stop loss (-42%) |
| 12-07 21:45 | PUPPE | -$1.93 | stop loss (-52%) |
| 12-07 22:15 | AXOLOTL | +$5.17 | take profit (+152%) |
| 12-07 23:00 | PERIJOVE | -$1.85 | stop loss (-47%) |

**Alert scorecard** (4151 FOMO alerts logged, 90 bought; 1368 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3807 | -18% | -31% | 25% | +36% | -19% |
| 6 hours | 3576 | -37% | -56% | 19% | -33% | -37% |
| 24 hours | 3054 | -38% | -74% | 13% | +1% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1506 | -14% | -22% | 27% |
| 1 hour | Not trending | 2301 | -21% | -40% | 25% |
| 1 hour | Graduated | 2989 | -10% | -18% | 30% |
| 1 hour | Still bonding | 818 | -49% | -100% | 10% |
| 6 hours | Trending | 1397 | -31% | -44% | 19% |
| 6 hours | Not trending | 2179 | -41% | -65% | 19% |
| 6 hours | Graduated | 2805 | -29% | -40% | 22% |
| 6 hours | Still bonding | 771 | -64% | -100% | 7% |
| 24 hours | Trending | 1192 | -29% | -66% | 14% |
| 24 hours | Not trending | 1862 | -44% | -79% | 12% |
| 24 hours | Graduated | 2429 | -32% | -63% | 15% |
| 24 hours | Still bonding | 625 | -60% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1528 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2279 | -24% | -46% | 21% |
| 6 hours | Copycat | 1425 | -26% | -37% | 25% |
| 6 hours | Not copycat | 2151 | -44% | -70% | 15% |
| 24 hours | Copycat | 1208 | -30% | -66% | 12% |
| 24 hours | Not copycat | 1846 | -43% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1368 | -18% | -34% | +1326% | -69% | -60% | -87% |
| skip: only … top traders still holding | 1297 | -38% | -68% | -55% | -81% | -48% | -88% |
| skip: top traders already selling | 1134 | -24% | -43% | -45% | -70% | -52% | -82% |
| skip: coin is … min old | 753 | -6% | -10% | -16% | -25% | -25% | -53% |
| skip: market cap $… outside range | 383 | -3% | -2% | -4% | -3% | -14% | -13% |
| skip: liquidity only $… | 192 | +21% | -100% | -41% | -100% | -32% | -100% |
| skip: top traders only bought $… | 139 | -18% | -5% | -18% | -8% | -24% | -26% |
| skip: no DEX Screener price yet | 103 | - | - | - | - | - | - |
| skip: already holding it | 36 | +47% | -28% | -46% | -79% | +4% | -92% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -76% | -92% |
| skip: already up …% since the alert | 8 | +10% | -58% | -82% | -87% | -91% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
