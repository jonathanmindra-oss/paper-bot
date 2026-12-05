# Paper-trading scoreboard

Updated 2026-12-05 20:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $65.37 (-34.6%) = cash $62.96 + open coins $2.41 (started $100.00)
- Closed trades: 53 | wins 13 | open 1
- Profit: -$33.02 | average win +$7.34 | average loss -$3.21
- Profit without the single best trade: -$45.66
- How trades ended: stop loss 40, take profit 13

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| AK6vLEkw | 12-05 19:40 | $4.02 | -40% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 04:15 | safecoin | +$4.68 | take profit (+107%) |
| 12-05 03:55 | DOOMO | -$2.73 | stop loss (-59%) |
| 12-05 03:30 | i=nu | -$2.06 | stop loss (-44%) |
| 12-05 07:40 | P=U55Y | -$2.25 | stop loss (-49%) |
| 12-05 09:50 | FREEZE | -$2.49 | stop loss (-56%) |
| 12-05 11:05 | Freeze | -$2.01 | stop loss (-46%) |
| 12-05 18:35 | Quanticular | -$1.86 | stop loss (-44%) |
| 12-05 18:45 | LAURA | -$2.17 | stop loss (-53%) |
| 12-05 19:00 | pode | +$4.94 | take profit (+132%) |
| 12-05 19:20 | BOTTOM | -$2.72 | stop loss (-64%) |

**Alert scorecard** (2456 FOMO alerts logged, 54 bought; 739 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2248 | -12% | -26% | 27% | +64% | -14% |
| 6 hours | 2088 | -35% | -50% | 20% | -19% | -35% |
| 24 hours | 1400 | -38% | -72% | 13% | +31% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 864 | -13% | -21% | 28% |
| 1 hour | Not trending | 1384 | -12% | -32% | 26% |
| 1 hour | Graduated | 1804 | -7% | -15% | 31% |
| 1 hour | Still bonding | 444 | -35% | -100% | 10% |
| 6 hours | Trending | 814 | -35% | -44% | 18% |
| 6 hours | Not trending | 1274 | -35% | -56% | 22% |
| 6 hours | Graduated | 1676 | -28% | -36% | 24% |
| 6 hours | Still bonding | 412 | -64% | -100% | 6% |
| 24 hours | Trending | 574 | -25% | -68% | 14% |
| 24 hours | Not trending | 826 | -47% | -78% | 12% |
| 24 hours | Graduated | 1125 | -28% | -61% | 15% |
| 24 hours | Still bonding | 275 | -82% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 997 | -10% | -16% | 31% |
| 1 hour | Not copycat | 1251 | -14% | -40% | 23% |
| 6 hours | Copycat | 956 | -30% | -36% | 24% |
| 6 hours | Not copycat | 1132 | -39% | -65% | 17% |
| 24 hours | Copycat | 619 | -25% | -67% | 12% |
| 24 hours | Not copycat | 781 | -49% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 761 | -39% | -65% | -56% | -79% | -42% | -87% |
| skip: under … FOMO traders | 739 | -14% | -30% | +2485% | -64% | -63% | -86% |
| skip: top traders already selling | 616 | -20% | -37% | -46% | -62% | -66% | -85% |
| skip: coin is … min old | 461 | -4% | -7% | -13% | -19% | -11% | -53% |
| skip: market cap $… outside range | 277 | -5% | -2% | -5% | -4% | -21% | -15% |
| skip: liquidity only $… | 118 | +92% | -100% | -25% | -100% | -75% | -95% |
| skip: top traders only bought $… | 85 | -17% | -4% | -19% | -11% | -32% | -30% |
| skip: no DEX Screener price yet | 44 | - | - | - | - | - | - |
| skip: already holding it | 23 | +47% | -40% | -40% | -82% | +54% | -94% |
| skip: bought it recently | 7 | -38% | -27% | -66% | -66% | -95% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 4 | +58% | -58% | -79% | -79% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
