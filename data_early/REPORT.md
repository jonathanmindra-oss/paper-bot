# Paper-trading scoreboard

Updated 2026-12-07 16:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $56.29 (-43.7%) = cash $51.46 + open coins $4.83 (started $100.00)
- Closed trades: 79 | wins 19 | open 1
- Profit: -$45.26 | average win +$6.38 | average loss -$2.77
- Profit without the single best trade: -$57.90
- How trades ended: stop loss 60, take profit 19

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Poppy | 12-07 15:45 | $3.28 | +48% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 19:45 | SCUM | -$1.96 | stop loss (-52%) |
| 12-06 22:30 | Cockroach | -$2.42 | stop loss (-67%) |
| 12-06 23:35 | HUWZbuhu | +$4.37 | take profit (+132%) |
| 12-07 00:40 | 👍 | -$2.80 | stop loss (-75%) |
| 12-07 05:55 | Singularity | -$1.69 | stop loss (-47%) |
| 12-07 07:40 | GOON | -$1.41 | stop loss (-40%) |
| 12-07 09:55 | DOOM | -$1.55 | stop loss (-46%) |
| 12-07 14:20 | BASALT | -$2.15 | stop loss (-66%) |
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |

**Alert scorecard** (3680 FOMO alerts logged, 80 bought; 1223 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3356 | -18% | -31% | 25% | +40% | -19% |
| 6 hours | 3226 | -37% | -55% | 19% | -33% | -37% |
| 24 hours | 2729 | -40% | -73% | 12% | +6% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1320 | -14% | -22% | 27% |
| 1 hour | Not trending | 2036 | -20% | -40% | 24% |
| 1 hour | Graduated | 2634 | -9% | -18% | 29% |
| 1 hour | Still bonding | 722 | -47% | -100% | 10% |
| 6 hours | Trending | 1252 | -32% | -45% | 19% |
| 6 hours | Not trending | 1974 | -40% | -61% | 19% |
| 6 hours | Graduated | 2538 | -29% | -40% | 22% |
| 6 hours | Still bonding | 688 | -63% | -100% | 7% |
| 24 hours | Trending | 1035 | -28% | -66% | 14% |
| 24 hours | Not trending | 1694 | -48% | -79% | 12% |
| 24 hours | Graduated | 2171 | -36% | -62% | 14% |
| 24 hours | Still bonding | 558 | -57% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1308 | -9% | -16% | 32% |
| 1 hour | Not copycat | 2048 | -23% | -45% | 21% |
| 6 hours | Copycat | 1262 | -28% | -37% | 24% |
| 6 hours | Not copycat | 1964 | -42% | -68% | 16% |
| 24 hours | Copycat | 1117 | -36% | -66% | 11% |
| 24 hours | Not copycat | 1612 | -43% | -80% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1223 | -19% | -36% | +1438% | -68% | -59% | -86% |
| skip: only … top traders still holding | 1193 | -40% | -68% | -53% | -80% | -49% | -88% |
| skip: top traders already selling | 941 | -24% | -43% | -47% | -70% | -60% | -81% |
| skip: coin is … min old | 674 | -4% | -9% | -15% | -25% | -25% | -53% |
| skip: market cap $… outside range | 357 | -4% | -2% | -4% | -3% | -20% | -15% |
| skip: liquidity only $… | 170 | +34% | -100% | -41% | -100% | -25% | -95% |
| skip: top traders only bought $… | 122 | -17% | -4% | -15% | -7% | -25% | -27% |
| skip: no DEX Screener price yet | 90 | - | - | - | - | - | - |
| skip: already holding it | 30 | +50% | -40% | -46% | -80% | +10% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
