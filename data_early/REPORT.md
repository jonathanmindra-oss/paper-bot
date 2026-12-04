# Paper-trading scoreboard

Updated 2026-12-04 16:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $103.23 (+3.2%) = cash $90.55 + open coins $12.68 (started $100.00)
- Closed trades: 31 | wins 10 | open 2
- Profit: +$3.75 | average win +$8.12 | average loss -$3.69
- Profit without the single best trade: -$8.89
- How trades ended: stop loss 21, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | +7% |
| CHAIN | 12-04 16:10 | $6.22 | -15% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 05:45 | BUFFETT | +$6.91 | take profit (+124%) |
| 12-04 06:15 | Jesus | +$6.62 | take profit (+111%) |
| 12-04 12:35 | Speter | +$9.57 | take profit (+150%) |
| 12-04 12:55 | Lucy | -$3.35 | stop loss (-50%) |
| 12-04 12:40 | Doomo | -$3.07 | stop loss (-46%) |
| 12-04 13:55 | Blindbench | -$4.07 | stop loss (-59%) |
| 12-04 14:00 | AEQUOR | +$6.59 | take profit (+101%) |
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |

**Alert scorecard** (1393 FOMO alerts logged, 33 bought; 388 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1261 | -23% | -29% | 26% | +3% | -24% |
| 6 hours | 1075 | -39% | -52% | 22% | -23% | -39% |
| 24 hours | 398 | -39% | -55% | 17% | -77% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 528 | -19% | -23% | 24% |
| 1 hour | Not trending | 733 | -26% | -37% | 27% |
| 1 hour | Graduated | 1022 | -11% | -20% | 29% |
| 1 hour | Still bonding | 239 | -72% | -100% | 12% |
| 6 hours | Trending | 447 | -34% | -47% | 21% |
| 6 hours | Not trending | 628 | -42% | -57% | 23% |
| 6 hours | Graduated | 893 | -31% | -42% | 25% |
| 6 hours | Still bonding | 182 | -78% | -100% | 6% |
| 24 hours | Trending | 178 | -29% | -53% | 16% |
| 24 hours | Not trending | 220 | -46% | -58% | 17% |
| 24 hours | Graduated | 344 | -30% | -40% | 19% |
| 24 hours | Still bonding | 54 | -94% | -100% | 2% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 562 | -12% | -19% | 28% |
| 1 hour | Not copycat | 699 | -32% | -43% | 24% |
| 6 hours | Copycat | 473 | -36% | -45% | 21% |
| 6 hours | Not copycat | 602 | -41% | -60% | 23% |
| 24 hours | Copycat | 159 | -51% | -62% | 11% |
| 24 hours | Not copycat | 239 | -30% | -50% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 427 | -41% | -72% | -57% | -78% | -50% | -77% |
| skip: under … FOMO traders | 388 | -20% | -39% | +5177% | -63% | -56% | -80% |
| skip: top traders already selling | 354 | -27% | -40% | -49% | -67% | -68% | -85% |
| skip: coin is … min old | 236 | -7% | -14% | -21% | -27% | -6% | -41% |
| skip: market cap $… outside range | 177 | -4% | -2% | -3% | +0% | -12% | -7% |
| skip: liquidity only $… | 62 | -64% | -100% | -82% | -100% | -87% | -100% |
| skip: top traders only bought $… | 44 | -11% | -3% | -9% | +0% | -3% | -4% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +94% | +11% | -8% | -92% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -87% | -87% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
