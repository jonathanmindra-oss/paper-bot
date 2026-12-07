# Paper-trading scoreboard

Updated 2026-12-07 15:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $49.45 (-50.5%) = cash $47.48 + open coins $1.97 (started $100.00)
- Closed trades: 78 | wins 18 | open 1
- Profit: -$49.49 | average win +$6.50 | average loss -$2.77
- Profit without the single best trade: -$62.13
- How trades ended: stop loss 60, take profit 18

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| POPPY | 12-07 15:25 | $3.03 | -35% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 19:10 | CAT | -$2.52 | stop loss (-65%) |
| 12-06 19:45 | SCUM | -$1.96 | stop loss (-52%) |
| 12-06 22:30 | Cockroach | -$2.42 | stop loss (-67%) |
| 12-06 23:35 | HUWZbuhu | +$4.37 | take profit (+132%) |
| 12-07 00:40 | 👍 | -$2.80 | stop loss (-75%) |
| 12-07 05:55 | Singularity | -$1.69 | stop loss (-47%) |
| 12-07 07:40 | GOON | -$1.41 | stop loss (-40%) |
| 12-07 09:55 | DOOM | -$1.55 | stop loss (-46%) |
| 12-07 14:20 | BASALT | -$2.15 | stop loss (-66%) |
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |

**Alert scorecard** (3659 FOMO alerts logged, 79 bought; 1217 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3338 | -17% | -31% | 25% | +40% | -19% |
| 6 hours | 3221 | -37% | -55% | 19% | -33% | -37% |
| 24 hours | 2714 | -40% | -73% | 12% | +8% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1313 | -14% | -22% | 27% |
| 1 hour | Not trending | 2025 | -19% | -39% | 24% |
| 1 hour | Graduated | 2624 | -9% | -18% | 29% |
| 1 hour | Still bonding | 714 | -47% | -100% | 10% |
| 6 hours | Trending | 1251 | -32% | -45% | 19% |
| 6 hours | Not trending | 1970 | -40% | -62% | 19% |
| 6 hours | Graduated | 2535 | -29% | -40% | 22% |
| 6 hours | Still bonding | 686 | -64% | -100% | 6% |
| 24 hours | Trending | 1028 | -28% | -66% | 14% |
| 24 hours | Not trending | 1686 | -48% | -79% | 12% |
| 24 hours | Graduated | 2163 | -36% | -62% | 14% |
| 24 hours | Still bonding | 551 | -57% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1297 | -9% | -15% | 32% |
| 1 hour | Not copycat | 2041 | -23% | -45% | 21% |
| 6 hours | Copycat | 1260 | -29% | -37% | 24% |
| 6 hours | Not copycat | 1961 | -42% | -68% | 16% |
| 24 hours | Copycat | 1116 | -36% | -66% | 11% |
| 24 hours | Not copycat | 1598 | -43% | -80% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1217 | -19% | -36% | +1444% | -69% | -59% | -86% |
| skip: only … top traders still holding | 1188 | -39% | -68% | -54% | -80% | -49% | -88% |
| skip: top traders already selling | 930 | -24% | -43% | -47% | -70% | -60% | -81% |
| skip: coin is … min old | 670 | -5% | -10% | -15% | -25% | -25% | -53% |
| skip: market cap $… outside range | 357 | -4% | -2% | -4% | -3% | -21% | -15% |
| skip: liquidity only $… | 170 | +35% | -100% | -43% | -100% | -24% | -95% |
| skip: top traders only bought $… | 122 | -17% | -4% | -15% | -8% | -25% | -27% |
| skip: no DEX Screener price yet | 90 | - | - | - | - | - | - |
| skip: already holding it | 30 | +50% | -40% | -46% | -80% | +14% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
