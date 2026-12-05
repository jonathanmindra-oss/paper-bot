# Paper-trading scoreboard

Updated 2026-12-05 06:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $75.54 (-24.5%) = cash $75.54 + open coins $0.00 (started $100.00)
- Closed trades: 46 | wins 12 | open 0
- Profit: -$24.46 | average win +$7.54 | average loss -$3.38
- Profit without the single best trade: -$37.10
- How trades ended: stop loss 34, take profit 12

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 21:25 | WAGIES | -$4.36 | stop loss (-81%) |
| 12-04 21:45 | qCAT | -$2.17 | stop loss (-42%) |
| 12-04 22:05 | $Aureus | -$2.32 | stop loss (-46%) |
| 12-05 00:15 | PI | -$3.76 | stop loss (-78%) |
| 12-05 00:55 | RETARDMAXXING | -$2.37 | stop loss (-51%) |
| 12-05 00:45 | 8qaUqpEv | +$4.61 | take profit (+105%) |
| 12-05 02:40 | 56A4As1E | -$3.07 | stop loss (-64%) |
| 12-05 04:15 | safecoin | +$4.68 | take profit (+107%) |
| 12-05 03:55 | DOOMO | -$2.73 | stop loss (-59%) |
| 12-05 03:30 | i=nu | -$2.06 | stop loss (-44%) |

**Alert scorecard** (2000 FOMO alerts logged, 46 bought; 576 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1839 | -11% | -28% | 26% | +79% | -14% |
| 6 hours | 1569 | -41% | -54% | 19% | -41% | -41% |
| 24 hours | 980 | -32% | -71% | 13% | +79% | -35% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 728 | -16% | -24% | 26% |
| 1 hour | Not trending | 1111 | -8% | -32% | 26% |
| 1 hour | Graduated | 1492 | -8% | -18% | 30% |
| 1 hour | Still bonding | 347 | -24% | -100% | 11% |
| 6 hours | Trending | 639 | -37% | -47% | 18% |
| 6 hours | Not trending | 930 | -44% | -60% | 20% |
| 6 hours | Graduated | 1269 | -32% | -42% | 22% |
| 6 hours | Still bonding | 300 | -79% | -100% | 5% |
| 24 hours | Trending | 415 | -21% | -71% | 13% |
| 24 hours | Not trending | 565 | -40% | -72% | 13% |
| 24 hours | Graduated | 809 | -22% | -62% | 15% |
| 24 hours | Still bonding | 171 | -78% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 844 | -13% | -18% | 29% |
| 1 hour | Not copycat | 995 | -10% | -41% | 24% |
| 6 hours | Copycat | 698 | -36% | -43% | 20% |
| 6 hours | Not copycat | 871 | -45% | -65% | 19% |
| 24 hours | Copycat | 421 | -19% | -71% | 10% |
| 24 hours | Not copycat | 559 | -42% | -73% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 602 | -44% | -71% | -61% | -83% | -22% | -84% |
| skip: under … FOMO traders | 576 | -18% | -31% | +3393% | -67% | -63% | -86% |
| skip: top traders already selling | 530 | -21% | -36% | -49% | -68% | -70% | -87% |
| skip: coin is … min old | 343 | -4% | -8% | -20% | -30% | -14% | -57% |
| skip: market cap $… outside range | 255 | -5% | -2% | -3% | -4% | -16% | -10% |
| skip: liquidity only $… | 89 | +129% | -100% | -83% | -100% | -72% | -95% |
| skip: top traders only bought $… | 68 | -13% | -4% | -13% | -7% | -27% | -25% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: already holding it | 19 | +71% | -38% | -33% | -82% | +115% | -96% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 4 | -34% | -24% | -61% | -49% | -95% | -94% |
| skip: already up …% since the alert | 3 | +106% | -51% | -76% | -70% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
