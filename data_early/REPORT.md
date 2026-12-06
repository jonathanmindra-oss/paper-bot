# Paper-trading scoreboard

Updated 2026-12-06 03:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $57.03 (-43.0%) = cash $57.03 + open coins $0.00 (started $100.00)
- Closed trades: 62 | wins 14 | open 0
- Profit: -$42.97 | average win +$7.11 | average loss -$2.97
- Profit without the single best trade: -$55.61
- How trades ended: stop loss 48, take profit 14

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 19:20 | BOTTOM | -$2.72 | stop loss (-64%) |
| 12-05 20:10 | AK6vLEkw | -$1.85 | stop loss (-45%) |
| 12-05 20:20 | Realcoin | -$2.08 | stop loss (-52%) |
| 12-05 20:40 | DIC | -$2.06 | stop loss (-54%) |
| 12-05 22:45 | worth | -$1.79 | stop loss (-48%) |
| 12-05 23:10 | POLYBEAR | -$1.48 | stop loss (-40%) |
| 12-05 23:35 | INU | -$1.56 | stop loss (-44%) |
| 12-06 02:05 | CHUCHU | -$1.47 | stop loss (-43%) |
| 12-06 03:10 | TEST | +$4.12 | take profit (+130%) |
| 12-06 03:25 | ALM | -$1.78 | stop loss (-49%) |

**Alert scorecard** (2743 FOMO alerts logged, 62 bought; 837 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2508 | -16% | -29% | 25% | +45% | -17% |
| 6 hours | 2352 | -37% | -53% | 19% | -27% | -37% |
| 24 hours | 1770 | -34% | -69% | 13% | +40% | -36% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 948 | -15% | -22% | 26% |
| 1 hour | Not trending | 1560 | -16% | -37% | 25% |
| 1 hour | Graduated | 2007 | -10% | -18% | 29% |
| 1 hour | Still bonding | 501 | -39% | -100% | 10% |
| 6 hours | Trending | 900 | -36% | -47% | 18% |
| 6 hours | Not trending | 1452 | -37% | -58% | 20% |
| 6 hours | Graduated | 1885 | -30% | -39% | 22% |
| 6 hours | Still bonding | 467 | -65% | -100% | 7% |
| 24 hours | Trending | 704 | -26% | -65% | 15% |
| 24 hours | Not trending | 1066 | -40% | -73% | 12% |
| 24 hours | Graduated | 1442 | -28% | -56% | 15% |
| 24 hours | Still bonding | 328 | -61% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1068 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1440 | -19% | -44% | 22% |
| 6 hours | Copycat | 1036 | -31% | -37% | 23% |
| 6 hours | Not copycat | 1316 | -41% | -68% | 16% |
| 24 hours | Copycat | 815 | -30% | -62% | 11% |
| 24 hours | Not copycat | 955 | -38% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 867 | -42% | -68% | -58% | -80% | -46% | -89% |
| skip: under … FOMO traders | 837 | -16% | -33% | +2259% | -65% | -62% | -86% |
| skip: top traders already selling | 684 | -22% | -39% | -48% | -66% | -60% | -81% |
| skip: coin is … min old | 507 | -5% | -9% | -16% | -23% | -10% | -46% |
| skip: market cap $… outside range | 291 | -6% | -3% | -5% | -4% | -21% | -16% |
| skip: liquidity only $… | 128 | +74% | -100% | -27% | -100% | +4% | -95% |
| skip: top traders only bought $… | 99 | -17% | -4% | -16% | -9% | -27% | -24% |
| skip: no DEX Screener price yet | 63 | - | - | - | - | - | - |
| skip: already holding it | 23 | +47% | -40% | -42% | -84% | +40% | -94% |
| skip: bought it recently | 8 | -47% | -46% | -71% | -76% | -95% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |
| skip: already up …% since the alert | 5 | +31% | -66% | -79% | -79% | -91% | -91% |

## Coinbase trend rules

- Not started yet.
