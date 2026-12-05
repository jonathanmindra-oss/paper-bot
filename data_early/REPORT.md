# Paper-trading scoreboard

Updated 2026-12-05 21:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $60.99 (-39.0%) = cash $60.99 + open coins $0.00 (started $100.00)
- Closed trades: 56 | wins 13 | open 0
- Profit: -$39.01 | average win +$7.34 | average loss -$3.13
- Profit without the single best trade: -$51.65
- How trades ended: stop loss 43, take profit 13

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 07:40 | P=U55Y | -$2.25 | stop loss (-49%) |
| 12-05 09:50 | FREEZE | -$2.49 | stop loss (-56%) |
| 12-05 11:05 | Freeze | -$2.01 | stop loss (-46%) |
| 12-05 18:35 | Quanticular | -$1.86 | stop loss (-44%) |
| 12-05 18:45 | LAURA | -$2.17 | stop loss (-53%) |
| 12-05 19:00 | pode | +$4.94 | take profit (+132%) |
| 12-05 19:20 | BOTTOM | -$2.72 | stop loss (-64%) |
| 12-05 20:10 | AK6vLEkw | -$1.85 | stop loss (-45%) |
| 12-05 20:20 | Realcoin | -$2.08 | stop loss (-52%) |
| 12-05 20:40 | DIC | -$2.06 | stop loss (-54%) |

**Alert scorecard** (2512 FOMO alerts logged, 56 bought; 753 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2312 | -14% | -27% | 26% | +54% | -15% |
| 6 hours | 2120 | -35% | -50% | 21% | -19% | -36% |
| 24 hours | 1444 | -38% | -71% | 13% | +26% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 888 | -14% | -22% | 27% |
| 1 hour | Not trending | 1424 | -13% | -34% | 26% |
| 1 hour | Graduated | 1851 | -8% | -17% | 30% |
| 1 hour | Still bonding | 461 | -35% | -100% | 10% |
| 6 hours | Trending | 823 | -35% | -43% | 19% |
| 6 hours | Not trending | 1297 | -35% | -56% | 22% |
| 6 hours | Graduated | 1700 | -28% | -36% | 24% |
| 6 hours | Still bonding | 420 | -63% | -100% | 6% |
| 24 hours | Trending | 599 | -24% | -66% | 15% |
| 24 hours | Not trending | 845 | -47% | -78% | 12% |
| 24 hours | Graduated | 1160 | -27% | -61% | 15% |
| 24 hours | Still bonding | 284 | -80% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1019 | -11% | -17% | 31% |
| 1 hour | Not copycat | 1293 | -16% | -41% | 23% |
| 6 hours | Copycat | 963 | -30% | -36% | 24% |
| 6 hours | Not copycat | 1157 | -39% | -65% | 18% |
| 24 hours | Copycat | 639 | -25% | -66% | 13% |
| 24 hours | Not copycat | 805 | -48% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 773 | -40% | -65% | -56% | -79% | -42% | -87% |
| skip: under … FOMO traders | 753 | -14% | -31% | +2438% | -64% | -63% | -85% |
| skip: top traders already selling | 637 | -21% | -38% | -46% | -62% | -64% | -85% |
| skip: coin is … min old | 476 | -5% | -8% | -13% | -20% | -11% | -53% |
| skip: market cap $… outside range | 277 | -5% | -2% | -5% | -4% | -21% | -14% |
| skip: liquidity only $… | 120 | +85% | -100% | -22% | -100% | -71% | -95% |
| skip: top traders only bought $… | 89 | -17% | -4% | -19% | -10% | -33% | -30% |
| skip: no DEX Screener price yet | 44 | - | - | - | - | - | - |
| skip: already holding it | 23 | +47% | -40% | -40% | -82% | +46% | -95% |
| skip: bought it recently | 7 | -40% | -44% | -66% | -66% | -95% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 4 | +58% | -58% | -79% | -79% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
