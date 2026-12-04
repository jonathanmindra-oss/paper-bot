# Paper-trading scoreboard

Updated 2026-12-04 16:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $104.44 (+4.4%) = cash $90.55 + open coins $13.89 (started $100.00)
- Closed trades: 31 | wins 10 | open 2
- Profit: +$3.75 | average win +$8.12 | average loss -$3.69
- Profit without the single best trade: -$8.89
- How trades ended: stop loss 21, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | +11% |
| CHAIN | 12-04 16:10 | $6.22 | -1% |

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

**Alert scorecard** (1385 FOMO alerts logged, 33 bought; 387 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1238 | -22% | -29% | 26% | +3% | -23% |
| 6 hours | 1071 | -39% | -53% | 22% | -23% | -39% |
| 24 hours | 377 | -38% | -54% | 17% | -77% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 516 | -18% | -24% | 25% |
| 1 hour | Not trending | 722 | -25% | -37% | 27% |
| 1 hour | Graduated | 1006 | -11% | -20% | 29% |
| 1 hour | Still bonding | 232 | -71% | -100% | 12% |
| 6 hours | Trending | 445 | -35% | -48% | 21% |
| 6 hours | Not trending | 626 | -42% | -57% | 23% |
| 6 hours | Graduated | 889 | -31% | -42% | 26% |
| 6 hours | Still bonding | 182 | -78% | -100% | 6% |
| 24 hours | Trending | 170 | -30% | -50% | 15% |
| 24 hours | Not trending | 207 | -45% | -55% | 18% |
| 24 hours | Graduated | 329 | -30% | -40% | 19% |
| 24 hours | Still bonding | 48 | -94% | -100% | 2% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 557 | -12% | -19% | 28% |
| 1 hour | Not copycat | 681 | -31% | -42% | 24% |
| 6 hours | Copycat | 471 | -36% | -46% | 21% |
| 6 hours | Not copycat | 600 | -41% | -60% | 23% |
| 24 hours | Copycat | 151 | -51% | -62% | 11% |
| 24 hours | Not copycat | 226 | -29% | -46% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 424 | -40% | -70% | -57% | -79% | -47% | -77% |
| skip: under … FOMO traders | 387 | -20% | -39% | +5193% | -63% | -55% | -79% |
| skip: top traders already selling | 353 | -27% | -40% | -49% | -67% | -68% | -85% |
| skip: coin is … min old | 234 | -7% | -14% | -21% | -27% | -10% | -45% |
| skip: market cap $… outside range | 176 | -4% | -2% | -3% | +0% | -12% | -7% |
| skip: liquidity only $… | 62 | -62% | -100% | -82% | -100% | -88% | -100% |
| skip: top traders only bought $… | 44 | -11% | -2% | -9% | +0% | -3% | -4% |
| skip: no DEX Screener price yet | 32 | - | - | - | - | - | - |
| skip: already holding it | 17 | +94% | +11% | -8% | -92% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | - | - | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
