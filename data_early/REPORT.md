# Paper-trading scoreboard

Updated 2026-12-07 22:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $63.31 (-36.7%) = cash $56.66 + open coins $6.65 (started $100.00)
- Closed trades: 85 | wins 22 | open 2
- Profit: -$36.24 | average win +$6.23 | average loss -$2.75
- Profit without the single best trade: -$48.88
- How trades ended: stop loss 63, take profit 22

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -26% |
| SATS | 12-07 21:15 | $3.63 | +13% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 09:55 | DOOM | -$1.55 | stop loss (-46%) |
| 12-07 14:20 | BASALT | -$2.15 | stop loss (-66%) |
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |
| 12-07 16:05 | Poppy | +$4.84 | take profit (+152%) |
| 12-07 17:10 | Thriller | -$1.82 | stop loss (-50%) |
| 12-07 20:00 | MIAOMIAO | +$6.01 | take profit (+179%) |
| 12-07 20:50 | 52iPuUUE | -$3.25 | stop loss (-85%) |
| 12-07 21:45 | PUPPE | -$1.93 | stop loss (-52%) |
| 12-07 22:15 | AXOLOTL | +$5.17 | take profit (+152%) |

**Alert scorecard** (4003 FOMO alerts logged, 87 bought; 1301 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3656 | -18% | -31% | 25% | +37% | -19% |
| 6 hours | 3417 | -37% | -56% | 19% | -31% | -37% |
| 24 hours | 2906 | -38% | -74% | 13% | +0% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1437 | -13% | -22% | 27% |
| 1 hour | Not trending | 2219 | -21% | -40% | 24% |
| 1 hour | Graduated | 2872 | -10% | -18% | 29% |
| 1 hour | Still bonding | 784 | -48% | -100% | 10% |
| 6 hours | Trending | 1346 | -31% | -46% | 19% |
| 6 hours | Not trending | 2071 | -41% | -63% | 19% |
| 6 hours | Graduated | 2687 | -29% | -40% | 22% |
| 6 hours | Still bonding | 730 | -65% | -100% | 6% |
| 24 hours | Trending | 1116 | -29% | -67% | 14% |
| 24 hours | Not trending | 1790 | -44% | -79% | 12% |
| 24 hours | Graduated | 2313 | -33% | -63% | 14% |
| 24 hours | Still bonding | 593 | -59% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1462 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2194 | -24% | -46% | 21% |
| 6 hours | Copycat | 1346 | -27% | -37% | 24% |
| 6 hours | Not copycat | 2071 | -43% | -70% | 15% |
| 24 hours | Copycat | 1174 | -30% | -66% | 12% |
| 24 hours | Not copycat | 1732 | -44% | -81% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1301 | -18% | -35% | +1368% | -69% | -60% | -87% |
| skip: only … top traders still holding | 1259 | -39% | -68% | -55% | -81% | -49% | -88% |
| skip: top traders already selling | 1080 | -23% | -43% | -46% | -71% | -52% | -82% |
| skip: coin is … min old | 731 | -5% | -10% | -16% | -25% | -27% | -54% |
| skip: market cap $… outside range | 370 | -3% | -2% | -4% | -3% | -14% | -14% |
| skip: liquidity only $… | 183 | +28% | -100% | -42% | -100% | -30% | -98% |
| skip: top traders only bought $… | 136 | -18% | -5% | -16% | -8% | -24% | -26% |
| skip: no DEX Screener price yet | 99 | - | - | - | - | - | - |
| skip: already holding it | 35 | +46% | -41% | -46% | -79% | +6% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
