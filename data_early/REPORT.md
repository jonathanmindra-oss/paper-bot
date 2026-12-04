# Paper-trading scoreboard

Updated 2026-12-04 11:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $106.82 (+6.8%) = cash $96.64 + open coins $10.18 (started $100.00)
- Closed trades: 23 | wins 8 | open 2
- Profit: +$9.82 | average win +$8.13 | average loss -$3.68
- Profit without the single best trade: -$2.82
- How trades ended: stop loss 15, take profit 8

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Speter | 12-04 09:25 | $6.59 | -18% |
| Lucy | 12-04 11:15 | $6.59 | -26% |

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

**Alert scorecard** (1172 FOMO alerts logged, 25 bought; 337 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1070 | -19% | -25% | 27% | +13% | -20% |
| 6 hours | 951 | -40% | -53% | 22% | -71% | -40% |
| 24 hours | 206 | -33% | -44% | 18% | -95% | -32% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 444 | -15% | -21% | 25% |
| 1 hour | Not trending | 626 | -22% | -32% | 28% |
| 1 hour | Graduated | 888 | -10% | -19% | 29% |
| 1 hour | Still bonding | 182 | -64% | -100% | 15% |
| 6 hours | Trending | 407 | -42% | -51% | 19% |
| 6 hours | Not trending | 544 | -39% | -54% | 24% |
| 6 hours | Graduated | 783 | -33% | -42% | 25% |
| 6 hours | Still bonding | 168 | -77% | -100% | 7% |
| 24 hours | Trending | 103 | -28% | -43% | 17% |
| 24 hours | Not trending | 103 | -38% | -45% | 19% |
| 24 hours | Graduated | 186 | -27% | -39% | 19% |
| 24 hours | Still bonding | 20 | -87% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 471 | -7% | -18% | 29% |
| 1 hour | Not copycat | 599 | -28% | -36% | 26% |
| 6 hours | Copycat | 413 | -37% | -49% | 20% |
| 6 hours | Not copycat | 538 | -43% | -56% | 23% |
| 24 hours | Copycat | 71 | -54% | -71% | 10% |
| 24 hours | Not copycat | 135 | -21% | -35% | 22% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 337 | -23% | -39% | +5812% | -67% | -57% | -77% |
| skip: only … top traders still holding | 336 | -33% | -65% | -54% | -77% | -27% | -51% |
| skip: top traders already selling | 324 | -25% | -37% | -50% | -67% | -63% | -70% |
| skip: coin is … min old | 206 | -7% | -14% | -25% | -31% | -18% | -55% |
| skip: market cap $… outside range | 151 | -5% | -2% | -0% | +2% | -7% | -6% |
| skip: liquidity only $… | 49 | -59% | -100% | -81% | -100% | -84% | -100% |
| skip: top traders only bought $… | 35 | -8% | -2% | -2% | +2% | -27% | -27% |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | +143% | +184% | -65% | -79% | - | - |
| skip: big-name copycat (…) | 5 | - | - | - | - | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | - | - |

## Coinbase trend rules

- Not started yet.
