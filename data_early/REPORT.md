# Paper-trading scoreboard

Updated 2026-12-07 21:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $58.33 (-41.7%) = cash $49.79 + open coins $8.54 (started $100.00)
- Closed trades: 83 | wins 21 | open 3
- Profit: -$39.48 | average win +$6.29 | average loss -$2.77
- Profit without the single best trade: -$52.12
- How trades ended: stop loss 62, take profit 21

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -4% |
| SATS | 12-07 21:15 | $3.63 | -17% |
| PUPPE | 12-07 21:20 | $3.63 | -38% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 05:55 | Singularity | -$1.69 | stop loss (-47%) |
| 12-07 07:40 | GOON | -$1.41 | stop loss (-40%) |
| 12-07 09:55 | DOOM | -$1.55 | stop loss (-46%) |
| 12-07 14:20 | BASALT | -$2.15 | stop loss (-66%) |
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |
| 12-07 16:05 | Poppy | +$4.84 | take profit (+152%) |
| 12-07 17:10 | Thriller | -$1.82 | stop loss (-50%) |
| 12-07 20:00 | MIAOMIAO | +$6.01 | take profit (+179%) |
| 12-07 20:50 | 52iPuUUE | -$3.25 | stop loss (-85%) |

**Alert scorecard** (3965 FOMO alerts logged, 86 bought; 1290 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3622 | -18% | -31% | 25% | +39% | -19% |
| 6 hours | 3370 | -37% | -55% | 19% | -35% | -37% |
| 24 hours | 2872 | -40% | -74% | 12% | +0% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1420 | -13% | -22% | 27% |
| 1 hour | Not trending | 2202 | -21% | -41% | 24% |
| 1 hour | Graduated | 2844 | -10% | -19% | 29% |
| 1 hour | Still bonding | 778 | -48% | -100% | 10% |
| 6 hours | Trending | 1325 | -33% | -45% | 19% |
| 6 hours | Not trending | 2045 | -40% | -63% | 19% |
| 6 hours | Graduated | 2645 | -30% | -40% | 22% |
| 6 hours | Still bonding | 725 | -65% | -100% | 6% |
| 24 hours | Trending | 1105 | -30% | -67% | 13% |
| 24 hours | Not trending | 1767 | -46% | -79% | 12% |
| 24 hours | Graduated | 2295 | -35% | -63% | 14% |
| 24 hours | Still bonding | 577 | -58% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1445 | -9% | -17% | 31% |
| 1 hour | Not copycat | 2177 | -24% | -46% | 21% |
| 6 hours | Copycat | 1315 | -28% | -37% | 24% |
| 6 hours | Not copycat | 2055 | -43% | -70% | 15% |
| 24 hours | Copycat | 1160 | -34% | -66% | 11% |
| 24 hours | Not copycat | 1712 | -44% | -81% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1290 | -18% | -36% | +1383% | -69% | -60% | -87% |
| skip: only … top traders still holding | 1248 | -39% | -68% | -55% | -81% | -49% | -88% |
| skip: top traders already selling | 1069 | -23% | -43% | -47% | -70% | -59% | -82% |
| skip: coin is … min old | 727 | -5% | -10% | -16% | -25% | -26% | -53% |
| skip: market cap $… outside range | 368 | -4% | -2% | -4% | -3% | -14% | -14% |
| skip: liquidity only $… | 180 | +28% | -100% | -42% | -100% | -29% | -95% |
| skip: top traders only bought $… | 135 | -18% | -5% | -16% | -8% | -24% | -26% |
| skip: no DEX Screener price yet | 97 | - | - | - | - | - | - |
| skip: already holding it | 32 | +46% | -41% | -46% | -79% | +6% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
