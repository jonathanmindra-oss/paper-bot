# Paper-trading scoreboard

Updated 2026-12-05 22:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $58.52 (-41.5%) = cash $55.65 + open coins $2.87 (started $100.00)
- Closed trades: 57 | wins 13 | open 1
- Profit: -$40.80 | average win +$7.34 | average loss -$3.10
- Profit without the single best trade: -$53.44
- How trades ended: stop loss 44, take profit 13

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| POLYBEAR | 12-05 22:45 | $3.55 | -19% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 09:50 | FREEZE | -$2.49 | stop loss (-56%) |
| 12-05 11:05 | Freeze | -$2.01 | stop loss (-46%) |
| 12-05 18:35 | Quanticular | -$1.86 | stop loss (-44%) |
| 12-05 18:45 | LAURA | -$2.17 | stop loss (-53%) |
| 12-05 19:00 | pode | +$4.94 | take profit (+132%) |
| 12-05 19:20 | BOTTOM | -$2.72 | stop loss (-64%) |
| 12-05 20:10 | AK6vLEkw | -$1.85 | stop loss (-45%) |
| 12-05 20:20 | Realcoin | -$2.08 | stop loss (-52%) |
| 12-05 20:40 | DIC | -$2.06 | stop loss (-54%) |
| 12-05 22:45 | worth | -$1.79 | stop loss (-48%) |

**Alert scorecard** (2567 FOMO alerts logged, 58 bought; 774 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2366 | -14% | -28% | 26% | +54% | -16% |
| 6 hours | 2157 | -35% | -50% | 20% | -19% | -36% |
| 24 hours | 1489 | -38% | -71% | 13% | +20% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 903 | -15% | -23% | 27% |
| 1 hour | Not trending | 1463 | -14% | -35% | 25% |
| 1 hour | Graduated | 1898 | -9% | -17% | 30% |
| 1 hour | Still bonding | 468 | -36% | -100% | 10% |
| 6 hours | Trending | 830 | -35% | -43% | 19% |
| 6 hours | Not trending | 1327 | -36% | -57% | 21% |
| 6 hours | Graduated | 1726 | -28% | -36% | 24% |
| 6 hours | Still bonding | 431 | -63% | -100% | 6% |
| 24 hours | Trending | 617 | -25% | -66% | 15% |
| 24 hours | Not trending | 872 | -47% | -78% | 13% |
| 24 hours | Graduated | 1198 | -28% | -61% | 15% |
| 24 hours | Still bonding | 291 | -79% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1040 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1326 | -16% | -41% | 22% |
| 6 hours | Copycat | 973 | -30% | -36% | 24% |
| 6 hours | Not copycat | 1184 | -40% | -65% | 17% |
| 24 hours | Copycat | 663 | -26% | -66% | 13% |
| 24 hours | Not copycat | 826 | -48% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 792 | -40% | -66% | -57% | -79% | -42% | -87% |
| skip: under … FOMO traders | 774 | -13% | -30% | +2434% | -64% | -63% | -86% |
| skip: top traders already selling | 653 | -22% | -39% | -46% | -63% | -64% | -85% |
| skip: coin is … min old | 479 | -6% | -8% | -14% | -21% | -11% | -52% |
| skip: market cap $… outside range | 286 | -5% | -2% | -5% | -4% | -21% | -14% |
| skip: liquidity only $… | 121 | +82% | -100% | -22% | -100% | -67% | -95% |
| skip: top traders only bought $… | 91 | -14% | -4% | -18% | -9% | -30% | -28% |
| skip: no DEX Screener price yet | 46 | - | - | - | - | - | - |
| skip: already holding it | 23 | +47% | -40% | -40% | -82% | +46% | -95% |
| skip: bought it recently | 7 | -40% | -44% | -66% | -66% | -95% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 5 | +31% | -66% | -79% | -79% | -91% | -91% |

## Coinbase trend rules

- Not started yet.
