# Paper-trading scoreboard

Updated 2026-12-06 04:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $60.33 (-39.7%) = cash $53.61 + open coins $6.72 (started $100.00)
- Closed trades: 62 | wins 14 | open 1
- Profit: -$42.97 | average win +$7.11 | average loss -$2.97
- Profit without the single best trade: -$55.61
- How trades ended: stop loss 48, take profit 14

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| inbox | 12-06 03:55 | $3.42 | +97% |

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

**Alert scorecard** (2762 FOMO alerts logged, 63 bought; 844 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2522 | -16% | -29% | 25% | +51% | -17% |
| 6 hours | 2372 | -37% | -54% | 19% | -27% | -37% |
| 24 hours | 1795 | -35% | -69% | 13% | +40% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 953 | -15% | -22% | 26% |
| 1 hour | Not trending | 1569 | -16% | -37% | 25% |
| 1 hour | Graduated | 2016 | -10% | -18% | 29% |
| 1 hour | Still bonding | 506 | -39% | -100% | 10% |
| 6 hours | Trending | 904 | -36% | -47% | 18% |
| 6 hours | Not trending | 1468 | -38% | -59% | 20% |
| 6 hours | Graduated | 1903 | -30% | -39% | 22% |
| 6 hours | Still bonding | 469 | -65% | -100% | 7% |
| 24 hours | Trending | 713 | -27% | -64% | 15% |
| 24 hours | Not trending | 1082 | -40% | -74% | 12% |
| 24 hours | Graduated | 1461 | -29% | -56% | 15% |
| 24 hours | Still bonding | 334 | -61% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1072 | -11% | -17% | 30% |
| 1 hour | Not copycat | 1450 | -19% | -44% | 22% |
| 6 hours | Copycat | 1042 | -31% | -37% | 23% |
| 6 hours | Not copycat | 1330 | -42% | -68% | 16% |
| 24 hours | Copycat | 828 | -30% | -62% | 11% |
| 24 hours | Not copycat | 967 | -39% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 873 | -42% | -69% | -58% | -80% | -47% | -89% |
| skip: under … FOMO traders | 844 | -16% | -32% | +2232% | -66% | -62% | -85% |
| skip: top traders already selling | 686 | -22% | -39% | -48% | -66% | -60% | -81% |
| skip: coin is … min old | 514 | -6% | -9% | -16% | -23% | -10% | -46% |
| skip: market cap $… outside range | 292 | -6% | -3% | -6% | -5% | -21% | -16% |
| skip: liquidity only $… | 128 | +72% | -100% | -27% | -100% | +1% | -95% |
| skip: top traders only bought $… | 99 | -18% | -4% | -17% | -10% | -29% | -24% |
| skip: no DEX Screener price yet | 64 | - | - | - | - | - | - |
| skip: already holding it | 24 | +47% | -40% | -42% | -84% | +40% | -94% |
| skip: bought it recently | 8 | -47% | -46% | -71% | -76% | -95% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |
| skip: already up …% since the alert | 5 | +31% | -66% | -81% | -87% | -91% | -91% |

## Coinbase trend rules

- Not started yet.
