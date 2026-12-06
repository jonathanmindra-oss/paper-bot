# Paper-trading scoreboard

Updated 2026-12-06 01:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $56.16 (-43.8%) = cash $56.16 + open coins $0.00 (started $100.00)
- Closed trades: 59 | wins 13 | open 0
- Profit: -$43.84 | average win +$7.34 | average loss -$3.03
- Profit without the single best trade: -$56.48
- How trades ended: stop loss 46, take profit 13

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 18:35 | Quanticular | -$1.86 | stop loss (-44%) |
| 12-05 18:45 | LAURA | -$2.17 | stop loss (-53%) |
| 12-05 19:00 | pode | +$4.94 | take profit (+132%) |
| 12-05 19:20 | BOTTOM | -$2.72 | stop loss (-64%) |
| 12-05 20:10 | AK6vLEkw | -$1.85 | stop loss (-45%) |
| 12-05 20:20 | Realcoin | -$2.08 | stop loss (-52%) |
| 12-05 20:40 | DIC | -$2.06 | stop loss (-54%) |
| 12-05 22:45 | worth | -$1.79 | stop loss (-48%) |
| 12-05 23:10 | POLYBEAR | -$1.48 | stop loss (-40%) |
| 12-05 23:35 | INU | -$1.56 | stop loss (-44%) |

**Alert scorecard** (2656 FOMO alerts logged, 59 bought; 825 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2454 | -15% | -29% | 25% | +48% | -17% |
| 6 hours | 2260 | -36% | -51% | 20% | -23% | -36% |
| 24 hours | 1624 | -33% | -69% | 14% | +48% | -35% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 931 | -15% | -23% | 26% |
| 1 hour | Not trending | 1523 | -16% | -37% | 25% |
| 1 hour | Graduated | 1966 | -10% | -18% | 29% |
| 1 hour | Still bonding | 488 | -37% | -100% | 10% |
| 6 hours | Trending | 869 | -36% | -44% | 18% |
| 6 hours | Not trending | 1391 | -36% | -56% | 21% |
| 6 hours | Graduated | 1813 | -29% | -37% | 23% |
| 6 hours | Still bonding | 447 | -64% | -100% | 6% |
| 24 hours | Trending | 651 | -25% | -65% | 15% |
| 24 hours | Not trending | 973 | -38% | -72% | 13% |
| 24 hours | Graduated | 1317 | -27% | -56% | 15% |
| 24 hours | Still bonding | 307 | -58% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1059 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1395 | -18% | -45% | 22% |
| 6 hours | Copycat | 1001 | -30% | -35% | 24% |
| 6 hours | Not copycat | 1259 | -41% | -66% | 17% |
| 24 hours | Copycat | 719 | -26% | -62% | 13% |
| 24 hours | Not copycat | 905 | -38% | -76% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 840 | -41% | -68% | -57% | -79% | -43% | -87% |
| skip: under … FOMO traders | 825 | -14% | -31% | +2335% | -67% | -62% | -85% |
| skip: top traders already selling | 667 | -22% | -40% | -46% | -63% | -61% | -82% |
| skip: coin is … min old | 491 | -6% | -9% | -15% | -22% | -10% | -48% |
| skip: market cap $… outside range | 287 | -6% | -3% | -5% | -4% | -20% | -14% |
| skip: liquidity only $… | 126 | +76% | -100% | -25% | -100% | +9% | -95% |
| skip: top traders only bought $… | 93 | -15% | -4% | -19% | -10% | -27% | -24% |
| skip: no DEX Screener price yet | 52 | - | - | - | - | - | - |
| skip: already holding it | 23 | +47% | -40% | -42% | -84% | +46% | -95% |
| skip: bought it recently | 7 | -40% | -44% | -71% | -76% | -95% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 5 | +31% | -66% | -79% | -79% | -91% | -91% |

## Coinbase trend rules

- Not started yet.
