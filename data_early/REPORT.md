# Paper-trading scoreboard

Updated 2026-12-05 06:50 UTC. Fake money only.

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

**Alert scorecard** (2026 FOMO alerts logged, 46 bought; 584 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1856 | -11% | -27% | 26% | +79% | -14% |
| 6 hours | 1597 | -36% | -54% | 19% | -11% | -37% |
| 24 hours | 1004 | -32% | -72% | 14% | +79% | -35% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 732 | -16% | -24% | 25% |
| 1 hour | Not trending | 1124 | -9% | -31% | 26% |
| 1 hour | Graduated | 1507 | -9% | -18% | 30% |
| 1 hour | Still bonding | 349 | -24% | -100% | 11% |
| 6 hours | Trending | 642 | -36% | -47% | 18% |
| 6 hours | Not trending | 955 | -36% | -59% | 20% |
| 6 hours | Graduated | 1291 | -30% | -41% | 23% |
| 6 hours | Still bonding | 306 | -62% | -100% | 6% |
| 24 hours | Trending | 424 | -19% | -71% | 14% |
| 24 hours | Not trending | 580 | -42% | -74% | 13% |
| 24 hours | Graduated | 829 | -22% | -63% | 15% |
| 24 hours | Still bonding | 175 | -79% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 856 | -13% | -18% | 29% |
| 1 hour | Not copycat | 1000 | -10% | -40% | 24% |
| 6 hours | Copycat | 704 | -35% | -42% | 20% |
| 6 hours | Not copycat | 893 | -37% | -65% | 19% |
| 24 hours | Copycat | 427 | -20% | -71% | 10% |
| 24 hours | Not copycat | 577 | -42% | -73% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 608 | -43% | -70% | -61% | -83% | -27% | -86% |
| skip: under … FOMO traders | 584 | -16% | -31% | +3326% | -67% | -63% | -86% |
| skip: top traders already selling | 536 | -21% | -36% | -46% | -67% | -66% | -86% |
| skip: coin is … min old | 354 | -4% | -8% | -20% | -27% | -14% | -57% |
| skip: market cap $… outside range | 256 | -5% | -2% | -4% | -4% | -16% | -10% |
| skip: liquidity only $… | 90 | +127% | -100% | -14% | -100% | -72% | -95% |
| skip: top traders only bought $… | 69 | -13% | -4% | -12% | -7% | -27% | -25% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: already holding it | 19 | +71% | -38% | -33% | -82% | +115% | -96% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 4 | -34% | -24% | -61% | -49% | -95% | -94% |
| skip: already up …% since the alert | 3 | +106% | -51% | -76% | -70% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
