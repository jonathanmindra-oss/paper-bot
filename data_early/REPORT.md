# Paper-trading scoreboard

Updated 2026-12-08 01:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $63.48 (-36.5%) = cash $53.29 + open coins $10.19 (started $100.00)
- Closed trades: 88 | wins 23 | open 3
- Profit: -$35.77 | average win +$6.13 | average loss -$2.72
- Profit without the single best trade: -$48.41
- How trades ended: stop loss 65, take profit 23

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -14% |
| XStrategy | 12-08 00:30 | $3.62 | -4% |
| CALLHOUSE | 12-08 01:55 | $3.85 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |
| 12-07 16:05 | Poppy | +$4.84 | take profit (+152%) |
| 12-07 17:10 | Thriller | -$1.82 | stop loss (-50%) |
| 12-07 20:00 | MIAOMIAO | +$6.01 | take profit (+179%) |
| 12-07 20:50 | 52iPuUUE | -$3.25 | stop loss (-85%) |
| 12-07 23:25 | SATS | -$1.57 | stop loss (-42%) |
| 12-07 21:45 | PUPPE | -$1.93 | stop loss (-52%) |
| 12-07 22:15 | AXOLOTL | +$5.17 | take profit (+152%) |
| 12-07 23:00 | PERIJOVE | -$1.85 | stop loss (-47%) |
| 12-08 01:50 | ballhog | +$3.89 | take profit (+112%) |

**Alert scorecard** (4158 FOMO alerts logged, 91 bought; 1369 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3812 | -18% | -31% | 25% | +36% | -19% |
| 6 hours | 3594 | -37% | -56% | 19% | -33% | -37% |
| 24 hours | 3063 | -38% | -74% | 13% | +1% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1507 | -14% | -22% | 27% |
| 1 hour | Not trending | 2305 | -21% | -40% | 25% |
| 1 hour | Graduated | 2993 | -10% | -18% | 30% |
| 1 hour | Still bonding | 819 | -49% | -100% | 10% |
| 6 hours | Trending | 1405 | -31% | -44% | 19% |
| 6 hours | Not trending | 2189 | -41% | -65% | 19% |
| 6 hours | Graduated | 2817 | -30% | -40% | 22% |
| 6 hours | Still bonding | 777 | -64% | -100% | 7% |
| 24 hours | Trending | 1194 | -29% | -66% | 14% |
| 24 hours | Not trending | 1869 | -44% | -79% | 12% |
| 24 hours | Graduated | 2433 | -32% | -63% | 15% |
| 24 hours | Still bonding | 630 | -60% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1530 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2282 | -24% | -46% | 21% |
| 6 hours | Copycat | 1431 | -26% | -37% | 25% |
| 6 hours | Not copycat | 2163 | -44% | -70% | 15% |
| 24 hours | Copycat | 1208 | -30% | -66% | 12% |
| 24 hours | Not copycat | 1855 | -44% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1369 | -18% | -34% | +1324% | -69% | -60% | -87% |
| skip: only … top traders still holding | 1300 | -38% | -68% | -55% | -81% | -48% | -88% |
| skip: top traders already selling | 1135 | -24% | -43% | -45% | -71% | -52% | -82% |
| skip: coin is … min old | 753 | -6% | -10% | -16% | -25% | -25% | -53% |
| skip: market cap $… outside range | 383 | -3% | -2% | -4% | -3% | -14% | -13% |
| skip: liquidity only $… | 192 | +21% | -100% | -41% | -100% | -32% | -100% |
| skip: top traders only bought $… | 139 | -18% | -5% | -18% | -9% | -24% | -26% |
| skip: no DEX Screener price yet | 103 | - | - | - | - | - | - |
| skip: already holding it | 36 | +47% | -28% | -48% | -80% | +4% | -92% |
| skip: bought it recently | 12 | -1% | -42% | -55% | -75% | -76% | -92% |
| skip: already up …% since the alert | 8 | +10% | -58% | -82% | -87% | -91% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
