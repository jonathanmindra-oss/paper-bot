# Paper-trading scoreboard

Updated 2026-12-08 08:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $63.10 (-36.9%) = cash $56.24 + open coins $6.86 (started $100.00)
- Closed trades: 91 | wins 24 | open 2
- Profit: -$36.48 | average win +$6.03 | average loss -$2.70
- Profit without the single best trade: -$49.12
- How trades ended: stop loss 67, take profit 24

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -10% |
| USFF | 12-08 08:20 | $3.81 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 20:00 | MIAOMIAO | +$6.01 | take profit (+179%) |
| 12-07 20:50 | 52iPuUUE | -$3.25 | stop loss (-85%) |
| 12-07 23:25 | SATS | -$1.57 | stop loss (-42%) |
| 12-07 21:45 | PUPPE | -$1.93 | stop loss (-52%) |
| 12-07 22:15 | AXOLOTL | +$5.17 | take profit (+152%) |
| 12-07 23:00 | PERIJOVE | -$1.85 | stop loss (-47%) |
| 12-08 02:30 | XStrategy | +$3.64 | take profit (+105%) |
| 12-08 01:50 | ballhog | +$3.89 | take profit (+112%) |
| 12-08 02:00 | CALLHOUSE | -$2.55 | stop loss (-65%) |
| 12-08 04:45 | T37 | -$1.80 | stop loss (-45%) |

**Alert scorecard** (4273 FOMO alerts logged, 93 bought; 1453 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3948 | -19% | -31% | 25% | +34% | -20% |
| 6 hours | 3859 | -37% | -56% | 19% | -35% | -37% |
| 24 hours | 3210 | -38% | -74% | 13% | -1% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1553 | -14% | -22% | 27% |
| 1 hour | Not trending | 2395 | -22% | -41% | 24% |
| 1 hour | Graduated | 3097 | -10% | -19% | 29% |
| 1 hour | Still bonding | 851 | -50% | -100% | 10% |
| 6 hours | Trending | 1531 | -31% | -47% | 19% |
| 6 hours | Not trending | 2328 | -40% | -65% | 19% |
| 6 hours | Graduated | 3034 | -29% | -42% | 23% |
| 6 hours | Still bonding | 825 | -66% | -100% | 6% |
| 24 hours | Trending | 1251 | -30% | -67% | 14% |
| 24 hours | Not trending | 1959 | -44% | -79% | 12% |
| 24 hours | Graduated | 2532 | -32% | -63% | 15% |
| 24 hours | Still bonding | 678 | -61% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1555 | -9% | -17% | 31% |
| 1 hour | Not copycat | 2393 | -25% | -44% | 21% |
| 6 hours | Copycat | 1540 | -26% | -39% | 25% |
| 6 hours | Not copycat | 2319 | -43% | -70% | 16% |
| 24 hours | Copycat | 1257 | -30% | -67% | 12% |
| 24 hours | Not copycat | 1953 | -44% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1453 | -20% | -36% | +1219% | -69% | -60% | -87% |
| skip: only … top traders still holding | 1353 | -39% | -68% | -54% | -80% | -48% | -88% |
| skip: top traders already selling | 1153 | -24% | -42% | -42% | -71% | -54% | -82% |
| skip: coin is … min old | 774 | -6% | -10% | -17% | -26% | -25% | -53% |
| skip: market cap $… outside range | 392 | -3% | -2% | -5% | -3% | -14% | -13% |
| skip: liquidity only $… | 200 | +19% | -100% | -45% | -100% | -34% | -100% |
| skip: top traders only bought $… | 140 | -19% | -5% | -18% | -9% | -21% | -25% |
| skip: no DEX Screener price yet | 104 | - | - | - | - | - | - |
| skip: already holding it | 37 | +45% | -23% | -47% | -77% | +1% | -92% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -77% | -87% |
| skip: already up …% since the alert | 8 | +10% | -58% | -83% | -89% | -91% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
