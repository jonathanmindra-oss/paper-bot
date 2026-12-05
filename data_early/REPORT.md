# Paper-trading scoreboard

Updated 2026-12-05 22:00 UTC. Fake money only.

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

**Alert scorecard** (2532 FOMO alerts logged, 56 bought; 762 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2335 | -14% | -28% | 26% | +54% | -15% |
| 6 hours | 2136 | -35% | -50% | 21% | -19% | -35% |
| 24 hours | 1462 | -38% | -72% | 13% | +20% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 897 | -14% | -22% | 27% |
| 1 hour | Not trending | 1438 | -13% | -33% | 26% |
| 1 hour | Graduated | 1872 | -8% | -17% | 30% |
| 1 hour | Still bonding | 463 | -36% | -100% | 10% |
| 6 hours | Trending | 825 | -35% | -43% | 19% |
| 6 hours | Not trending | 1311 | -35% | -56% | 22% |
| 6 hours | Graduated | 1712 | -28% | -36% | 24% |
| 6 hours | Still bonding | 424 | -63% | -100% | 7% |
| 24 hours | Trending | 609 | -25% | -66% | 14% |
| 24 hours | Not trending | 853 | -48% | -78% | 12% |
| 24 hours | Graduated | 1175 | -28% | -61% | 15% |
| 24 hours | Still bonding | 287 | -80% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1028 | -11% | -17% | 31% |
| 1 hour | Not copycat | 1307 | -16% | -41% | 23% |
| 6 hours | Copycat | 970 | -30% | -36% | 24% |
| 6 hours | Not copycat | 1166 | -39% | -65% | 18% |
| 24 hours | Copycat | 650 | -26% | -66% | 12% |
| 24 hours | Not copycat | 812 | -48% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 778 | -40% | -65% | -57% | -79% | -42% | -87% |
| skip: under … FOMO traders | 762 | -14% | -30% | +2438% | -64% | -63% | -86% |
| skip: top traders already selling | 639 | -21% | -39% | -46% | -62% | -64% | -85% |
| skip: coin is … min old | 478 | -5% | -8% | -13% | -21% | -11% | -53% |
| skip: market cap $… outside range | 285 | -5% | -2% | -5% | -4% | -21% | -14% |
| skip: liquidity only $… | 120 | +84% | -100% | -22% | -100% | -72% | -95% |
| skip: top traders only bought $… | 91 | -15% | -4% | -18% | -9% | -33% | -30% |
| skip: no DEX Screener price yet | 44 | - | - | - | - | - | - |
| skip: already holding it | 23 | +47% | -40% | -40% | -82% | +46% | -95% |
| skip: bought it recently | 7 | -40% | -44% | -66% | -66% | -95% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 5 | +58% | -58% | -79% | -79% | -91% | -91% |

## Coinbase trend rules

- Not started yet.
