# Paper-trading scoreboard

Updated 2026-12-06 02:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $53.65 (-46.3%) = cash $51.41 + open coins $2.24 (started $100.00)
- Closed trades: 60 | wins 13 | open 1
- Profit: -$45.31 | average win +$7.34 | average loss -$2.99
- Profit without the single best trade: -$57.95
- How trades ended: stop loss 47, take profit 13

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TEST | 12-06 02:45 | $3.28 | -31% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 18:45 | LAURA | -$2.17 | stop loss (-53%) |
| 12-05 19:00 | pode | +$4.94 | take profit (+132%) |
| 12-05 19:20 | BOTTOM | -$2.72 | stop loss (-64%) |
| 12-05 20:10 | AK6vLEkw | -$1.85 | stop loss (-45%) |
| 12-05 20:20 | Realcoin | -$2.08 | stop loss (-52%) |
| 12-05 20:40 | DIC | -$2.06 | stop loss (-54%) |
| 12-05 22:45 | worth | -$1.79 | stop loss (-48%) |
| 12-05 23:10 | POLYBEAR | -$1.48 | stop loss (-40%) |
| 12-05 23:35 | INU | -$1.56 | stop loss (-44%) |
| 12-06 02:05 | CHUCHU | -$1.47 | stop loss (-43%) |

**Alert scorecard** (2718 FOMO alerts logged, 61 bought; 834 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2486 | -16% | -29% | 25% | +48% | -17% |
| 6 hours | 2329 | -37% | -53% | 19% | -27% | -37% |
| 24 hours | 1720 | -34% | -69% | 13% | +45% | -36% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 936 | -15% | -22% | 26% |
| 1 hour | Not trending | 1550 | -16% | -37% | 25% |
| 1 hour | Graduated | 1986 | -10% | -18% | 29% |
| 1 hour | Still bonding | 500 | -39% | -100% | 10% |
| 6 hours | Trending | 895 | -36% | -46% | 18% |
| 6 hours | Not trending | 1434 | -37% | -57% | 20% |
| 6 hours | Graduated | 1868 | -30% | -38% | 23% |
| 6 hours | Still bonding | 461 | -64% | -100% | 7% |
| 24 hours | Trending | 681 | -26% | -64% | 15% |
| 24 hours | Not trending | 1039 | -40% | -74% | 12% |
| 24 hours | Graduated | 1397 | -28% | -56% | 15% |
| 24 hours | Still bonding | 323 | -60% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1062 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1424 | -19% | -45% | 22% |
| 6 hours | Copycat | 1025 | -31% | -36% | 23% |
| 6 hours | Not copycat | 1304 | -41% | -68% | 17% |
| 24 hours | Copycat | 777 | -29% | -62% | 12% |
| 24 hours | Not copycat | 943 | -38% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 861 | -42% | -69% | -58% | -79% | -46% | -89% |
| skip: under … FOMO traders | 834 | -15% | -33% | +2284% | -65% | -62% | -86% |
| skip: top traders already selling | 678 | -22% | -39% | -47% | -65% | -61% | -81% |
| skip: coin is … min old | 503 | -6% | -9% | -15% | -23% | -10% | -47% |
| skip: market cap $… outside range | 290 | -6% | -3% | -5% | -4% | -21% | -15% |
| skip: liquidity only $… | 128 | +75% | -100% | -26% | -100% | +5% | -95% |
| skip: top traders only bought $… | 97 | -15% | -4% | -16% | -9% | -27% | -24% |
| skip: no DEX Screener price yet | 58 | - | - | - | - | - | - |
| skip: already holding it | 23 | +47% | -40% | -42% | -84% | +46% | -95% |
| skip: bought it recently | 8 | -40% | -44% | -71% | -76% | -95% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |
| skip: already up …% since the alert | 5 | +31% | -66% | -79% | -79% | -91% | -91% |

## Coinbase trend rules

- Not started yet.
