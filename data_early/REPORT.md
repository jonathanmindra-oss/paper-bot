# Paper-trading scoreboard

Updated 2026-12-07 17:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $58.91 (-41.1%) = cash $56.01 + open coins $2.90 (started $100.00)
- Closed trades: 80 | wins 20 | open 1
- Profit: -$40.42 | average win +$6.30 | average loss -$2.77
- Profit without the single best trade: -$53.06
- How trades ended: stop loss 60, take profit 20

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Thriller | 12-07 17:00 | $3.57 | -18% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 22:30 | Cockroach | -$2.42 | stop loss (-67%) |
| 12-06 23:35 | HUWZbuhu | +$4.37 | take profit (+132%) |
| 12-07 00:40 | 👍 | -$2.80 | stop loss (-75%) |
| 12-07 05:55 | Singularity | -$1.69 | stop loss (-47%) |
| 12-07 07:40 | GOON | -$1.41 | stop loss (-40%) |
| 12-07 09:55 | DOOM | -$1.55 | stop loss (-46%) |
| 12-07 14:20 | BASALT | -$2.15 | stop loss (-66%) |
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |
| 12-07 16:05 | Poppy | +$4.84 | take profit (+152%) |

**Alert scorecard** (3737 FOMO alerts logged, 81 bought; 1232 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3406 | -17% | -31% | 26% | +42% | -18% |
| 6 hours | 3242 | -37% | -55% | 19% | -33% | -37% |
| 24 hours | 2757 | -40% | -74% | 12% | +6% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1342 | -13% | -22% | 27% |
| 1 hour | Not trending | 2064 | -19% | -39% | 24% |
| 1 hour | Graduated | 2678 | -9% | -18% | 30% |
| 1 hour | Still bonding | 728 | -45% | -100% | 10% |
| 6 hours | Trending | 1262 | -32% | -45% | 19% |
| 6 hours | Not trending | 1980 | -40% | -61% | 19% |
| 6 hours | Graduated | 2551 | -29% | -40% | 22% |
| 6 hours | Still bonding | 691 | -63% | -100% | 7% |
| 24 hours | Trending | 1047 | -28% | -66% | 14% |
| 24 hours | Not trending | 1710 | -48% | -79% | 12% |
| 24 hours | Graduated | 2191 | -36% | -62% | 14% |
| 24 hours | Still bonding | 566 | -58% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1338 | -8% | -16% | 32% |
| 1 hour | Not copycat | 2068 | -22% | -45% | 21% |
| 6 hours | Copycat | 1266 | -28% | -37% | 24% |
| 6 hours | Not copycat | 1976 | -42% | -69% | 16% |
| 24 hours | Copycat | 1119 | -36% | -66% | 11% |
| 24 hours | Not copycat | 1638 | -43% | -80% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1232 | -20% | -36% | +1424% | -69% | -59% | -86% |
| skip: only … top traders still holding | 1207 | -39% | -68% | -53% | -80% | -49% | -89% |
| skip: top traders already selling | 973 | -22% | -43% | -47% | -71% | -60% | -81% |
| skip: coin is … min old | 679 | -4% | -9% | -15% | -25% | -25% | -53% |
| skip: market cap $… outside range | 358 | -4% | -2% | -4% | -3% | -20% | -15% |
| skip: liquidity only $… | 172 | +33% | -100% | -41% | -100% | -26% | -95% |
| skip: top traders only bought $… | 124 | -17% | -4% | -15% | -8% | -26% | -28% |
| skip: no DEX Screener price yet | 90 | - | - | - | - | - | - |
| skip: already holding it | 30 | +50% | -40% | -46% | -80% | +10% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
