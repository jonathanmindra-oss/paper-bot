# Paper-trading scoreboard

Updated 2026-12-07 20:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $62.94 (-37.1%) = cash $56.47 + open coins $6.47 (started $100.00)
- Closed trades: 82 | wins 21 | open 2
- Profit: -$36.23 | average win +$6.29 | average loss -$2.76
- Profit without the single best trade: -$48.87
- How trades ended: stop loss 61, take profit 21

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | +11% |
| 52iPuUUE | 12-07 20:30 | $3.83 | -31% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 00:40 | 👍 | -$2.80 | stop loss (-75%) |
| 12-07 05:55 | Singularity | -$1.69 | stop loss (-47%) |
| 12-07 07:40 | GOON | -$1.41 | stop loss (-40%) |
| 12-07 09:55 | DOOM | -$1.55 | stop loss (-46%) |
| 12-07 14:20 | BASALT | -$2.15 | stop loss (-66%) |
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |
| 12-07 16:05 | Poppy | +$4.84 | take profit (+152%) |
| 12-07 17:10 | Thriller | -$1.82 | stop loss (-50%) |
| 12-07 20:00 | MIAOMIAO | +$6.01 | take profit (+179%) |

**Alert scorecard** (3932 FOMO alerts logged, 84 bought; 1278 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3581 | -18% | -31% | 25% | +39% | -19% |
| 6 hours | 3345 | -37% | -55% | 19% | -35% | -37% |
| 24 hours | 2851 | -40% | -74% | 12% | +0% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1400 | -13% | -22% | 27% |
| 1 hour | Not trending | 2181 | -21% | -40% | 24% |
| 1 hour | Graduated | 2811 | -9% | -18% | 29% |
| 1 hour | Still bonding | 770 | -47% | -100% | 10% |
| 6 hours | Trending | 1317 | -33% | -45% | 19% |
| 6 hours | Not trending | 2028 | -40% | -63% | 19% |
| 6 hours | Graduated | 2629 | -30% | -40% | 22% |
| 6 hours | Still bonding | 716 | -65% | -100% | 6% |
| 24 hours | Trending | 1099 | -30% | -67% | 14% |
| 24 hours | Not trending | 1752 | -47% | -79% | 12% |
| 24 hours | Graduated | 2279 | -36% | -63% | 14% |
| 24 hours | Still bonding | 572 | -58% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1428 | -9% | -17% | 31% |
| 1 hour | Not copycat | 2153 | -23% | -45% | 21% |
| 6 hours | Copycat | 1302 | -28% | -36% | 24% |
| 6 hours | Not copycat | 2043 | -43% | -70% | 15% |
| 24 hours | Copycat | 1148 | -35% | -66% | 11% |
| 24 hours | Not copycat | 1703 | -44% | -80% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1278 | -18% | -36% | +1396% | -69% | -60% | -87% |
| skip: only … top traders still holding | 1244 | -39% | -69% | -54% | -80% | -49% | -88% |
| skip: top traders already selling | 1056 | -23% | -43% | -47% | -70% | -59% | -82% |
| skip: coin is … min old | 722 | -5% | -9% | -15% | -25% | -25% | -53% |
| skip: market cap $… outside range | 363 | -4% | -2% | -4% | -3% | -20% | -14% |
| skip: liquidity only $… | 179 | +29% | -100% | -42% | -100% | -28% | -95% |
| skip: top traders only bought $… | 134 | -18% | -5% | -16% | -8% | -24% | -25% |
| skip: no DEX Screener price yet | 96 | - | - | - | - | - | - |
| skip: already holding it | 31 | +46% | -41% | -46% | -79% | +6% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
