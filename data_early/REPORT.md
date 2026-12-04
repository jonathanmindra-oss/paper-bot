# Paper-trading scoreboard

Updated 2026-12-04 11:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $108.18 (+8.2%) = cash $96.64 + open coins $11.54 (started $100.00)
- Closed trades: 23 | wins 8 | open 2
- Profit: +$9.82 | average win +$8.13 | average loss -$3.68
- Profit without the single best trade: -$2.82
- How trades ended: stop loss 15, take profit 8

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Speter | 12-04 09:25 | $6.59 | -15% |
| Lucy | 12-04 11:15 | $6.59 | -9% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 21:35 | OPCAT | +$12.64 | take profit (+266%) |
| 12-03 22:20 | OPCAT | +$7.08 | take profit (+135%) |
| 12-04 00:40 | 4V8HWs74 | -$4.37 | stop loss (-74%) |
| 12-04 02:20 | MINECRAFT2 | +$5.74 | take profit (+107%) |
| 12-04 03:35 | MOOSUZY | +$6.04 | take profit (+106%) |
| 12-04 03:55 | Totem | -$2.69 | stop loss (-42%) |
| 12-04 04:50 | BOB | -$2.58 | stop loss (-41%) |
| 12-04 04:45 | VAEL | -$3.10 | stop loss (-50%) |
| 12-04 05:45 | BUFFETT | +$6.91 | take profit (+124%) |
| 12-04 06:15 | Jesus | +$6.62 | take profit (+111%) |

**Alert scorecard** (1179 FOMO alerts logged, 25 bought; 338 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1077 | -19% | -25% | 27% | +13% | -20% |
| 6 hours | 971 | -41% | -53% | 22% | -71% | -40% |
| 24 hours | 219 | -35% | -47% | 17% | -92% | -34% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 449 | -15% | -21% | 26% |
| 1 hour | Not trending | 628 | -22% | -32% | 28% |
| 1 hour | Graduated | 895 | -10% | -19% | 30% |
| 1 hour | Still bonding | 182 | -64% | -100% | 15% |
| 6 hours | Trending | 411 | -42% | -51% | 19% |
| 6 hours | Not trending | 560 | -40% | -55% | 24% |
| 6 hours | Graduated | 800 | -33% | -43% | 25% |
| 6 hours | Still bonding | 171 | -77% | -100% | 6% |
| 24 hours | Trending | 107 | -30% | -53% | 16% |
| 24 hours | Not trending | 112 | -40% | -45% | 18% |
| 24 hours | Graduated | 195 | -29% | -40% | 18% |
| 24 hours | Still bonding | 24 | -89% | -100% | 4% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 475 | -7% | -18% | 29% |
| 1 hour | Not copycat | 602 | -28% | -36% | 26% |
| 6 hours | Copycat | 419 | -37% | -49% | 21% |
| 6 hours | Not copycat | 552 | -44% | -58% | 23% |
| 24 hours | Copycat | 80 | -55% | -71% | 9% |
| 24 hours | Not copycat | 139 | -24% | -39% | 22% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 338 | -33% | -65% | -55% | -77% | -33% | -56% |
| skip: under … FOMO traders | 338 | -23% | -39% | +5602% | -67% | -58% | -79% |
| skip: top traders already selling | 326 | -25% | -37% | -51% | -67% | -64% | -73% |
| skip: coin is … min old | 206 | -7% | -14% | -25% | -31% | -20% | -58% |
| skip: market cap $… outside range | 154 | -5% | -2% | -0% | +2% | -8% | -6% |
| skip: liquidity only $… | 49 | -59% | -100% | -81% | -100% | -84% | -100% |
| skip: top traders only bought $… | 35 | -8% | -2% | -4% | +4% | -27% | -27% |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | +143% | +184% | -77% | -96% | - | - |
| skip: big-name copycat (…) | 5 | -60% | -60% | - | - | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | - | - |

## Coinbase trend rules

- Not started yet.
