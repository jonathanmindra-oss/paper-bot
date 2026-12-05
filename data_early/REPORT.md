# Paper-trading scoreboard

Updated 2026-12-05 23:40 UTC. Fake money only.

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

**Alert scorecard** (2599 FOMO alerts logged, 59 bought; 785 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2388 | -15% | -28% | 26% | +54% | -16% |
| 6 hours | 2185 | -35% | -50% | 20% | -19% | -36% |
| 24 hours | 1538 | -38% | -71% | 14% | +20% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 909 | -14% | -22% | 27% |
| 1 hour | Not trending | 1479 | -15% | -36% | 25% |
| 1 hour | Graduated | 1918 | -9% | -18% | 29% |
| 1 hour | Still bonding | 470 | -37% | -100% | 10% |
| 6 hours | Trending | 837 | -35% | -43% | 19% |
| 6 hours | Not trending | 1348 | -35% | -56% | 21% |
| 6 hours | Graduated | 1749 | -28% | -36% | 24% |
| 6 hours | Still bonding | 436 | -64% | -100% | 6% |
| 24 hours | Trending | 632 | -25% | -65% | 15% |
| 24 hours | Not trending | 906 | -46% | -76% | 13% |
| 24 hours | Graduated | 1243 | -28% | -60% | 16% |
| 24 hours | Still bonding | 295 | -78% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1048 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1340 | -17% | -42% | 22% |
| 6 hours | Copycat | 980 | -30% | -36% | 24% |
| 6 hours | Not copycat | 1205 | -40% | -65% | 17% |
| 24 hours | Copycat | 682 | -26% | -65% | 13% |
| 24 hours | Not copycat | 856 | -47% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 811 | -41% | -67% | -57% | -80% | -42% | -87% |
| skip: under … FOMO traders | 785 | -13% | -28% | +2382% | -64% | -62% | -85% |
| skip: top traders already selling | 658 | -22% | -39% | -46% | -63% | -64% | -85% |
| skip: coin is … min old | 484 | -6% | -8% | -14% | -21% | -10% | -52% |
| skip: market cap $… outside range | 286 | -6% | -3% | -5% | -4% | -21% | -14% |
| skip: liquidity only $… | 123 | +82% | -100% | -23% | -100% | -68% | -95% |
| skip: top traders only bought $… | 91 | -15% | -4% | -18% | -9% | -29% | -25% |
| skip: no DEX Screener price yet | 46 | - | - | - | - | - | - |
| skip: already holding it | 23 | +47% | -40% | -40% | -82% | +46% | -95% |
| skip: bought it recently | 7 | -40% | -44% | -66% | -66% | -95% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 5 | +31% | -66% | -79% | -79% | -91% | -91% |

## Coinbase trend rules

- Not started yet.
