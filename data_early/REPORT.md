# Paper-trading scoreboard

Updated 2026-12-05 05:20 UTC. Fake money only.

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

**Alert scorecard** (1974 FOMO alerts logged, 46 bought; 567 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1805 | -11% | -27% | 26% | +79% | -13% |
| 6 hours | 1516 | -41% | -55% | 19% | -41% | -41% |
| 24 hours | 948 | -34% | -71% | 13% | +35% | -35% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 718 | -16% | -23% | 25% |
| 1 hour | Not trending | 1087 | -8% | -32% | 26% |
| 1 hour | Graduated | 1470 | -9% | -18% | 30% |
| 1 hour | Still bonding | 335 | -21% | -100% | 11% |
| 6 hours | Trending | 625 | -37% | -47% | 18% |
| 6 hours | Not trending | 891 | -45% | -61% | 19% |
| 6 hours | Graduated | 1222 | -32% | -43% | 22% |
| 6 hours | Still bonding | 294 | -79% | -100% | 5% |
| 24 hours | Trending | 406 | -27% | -72% | 12% |
| 24 hours | Not trending | 542 | -39% | -70% | 14% |
| 24 hours | Graduated | 781 | -24% | -62% | 14% |
| 24 hours | Still bonding | 167 | -78% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 832 | -13% | -18% | 29% |
| 1 hour | Not copycat | 973 | -9% | -41% | 24% |
| 6 hours | Copycat | 674 | -36% | -44% | 19% |
| 6 hours | Not copycat | 842 | -45% | -67% | 19% |
| 24 hours | Copycat | 412 | -18% | -71% | 10% |
| 24 hours | Not copycat | 536 | -45% | -71% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 591 | -44% | -72% | -60% | -83% | -22% | -83% |
| skip: under … FOMO traders | 567 | -18% | -33% | +3513% | -67% | -62% | -85% |
| skip: top traders already selling | 528 | -21% | -36% | -49% | -68% | -69% | -86% |
| skip: coin is … min old | 333 | -4% | -8% | -20% | -30% | -16% | -57% |
| skip: market cap $… outside range | 252 | -5% | -2% | -4% | -4% | -15% | -10% |
| skip: liquidity only $… | 89 | +138% | -100% | -83% | -100% | -71% | -95% |
| skip: top traders only bought $… | 68 | -13% | -4% | -12% | -2% | -25% | -27% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: already holding it | 19 | +71% | -38% | -33% | -82% | +194% | -95% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 4 | -34% | -24% | -61% | -49% | -95% | -94% |
| skip: already up …% since the alert | 3 | +106% | -51% | -76% | -70% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
