# Paper-trading scoreboard

Updated 2026-12-05 03:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $79.98 (-20.0%) = cash $62.03 + open coins $17.95 (started $100.00)
- Closed trades: 43 | wins 11 | open 3
- Profit: -$24.35 | average win +$7.80 | average loss -$3.44
- Profit without the single best trade: -$36.99
- How trades ended: stop loss 32, take profit 11

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| safecoin | 12-05 03:00 | $4.54 | +69% |
| DOOMO | 12-05 03:20 | $4.54 | +29% |
| i=nu | 12-05 03:25 | $4.54 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |
| 12-04 21:15 | luticoin | -$2.27 | stop loss (-40%) |
| 12-04 21:25 | WAGIES | -$4.36 | stop loss (-81%) |
| 12-04 21:45 | qCAT | -$2.17 | stop loss (-42%) |
| 12-04 22:05 | $Aureus | -$2.32 | stop loss (-46%) |
| 12-05 00:15 | PI | -$3.76 | stop loss (-78%) |
| 12-05 00:55 | RETARDMAXXING | -$2.37 | stop loss (-51%) |
| 12-05 00:45 | 8qaUqpEv | +$4.61 | take profit (+105%) |
| 12-05 02:40 | 56A4As1E | -$3.07 | stop loss (-64%) |

**Alert scorecard** (1891 FOMO alerts logged, 46 bought; 539 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1683 | -10% | -27% | 26% | +87% | -12% |
| 6 hours | 1444 | -41% | -56% | 19% | -39% | -41% |
| 24 hours | 871 | -30% | -68% | 14% | +64% | -32% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 664 | -16% | -23% | 25% |
| 1 hour | Not trending | 1019 | -6% | -32% | 26% |
| 1 hour | Graduated | 1366 | -8% | -18% | 29% |
| 1 hour | Still bonding | 317 | -17% | -100% | 12% |
| 6 hours | Trending | 599 | -36% | -47% | 19% |
| 6 hours | Not trending | 845 | -45% | -62% | 19% |
| 6 hours | Graduated | 1160 | -32% | -43% | 22% |
| 6 hours | Still bonding | 284 | -79% | -100% | 5% |
| 24 hours | Trending | 376 | -22% | -69% | 13% |
| 24 hours | Not trending | 495 | -35% | -66% | 14% |
| 24 hours | Graduated | 725 | -20% | -59% | 15% |
| 24 hours | Still bonding | 146 | -76% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 756 | -13% | -18% | 28% |
| 1 hour | Not copycat | 927 | -7% | -40% | 24% |
| 6 hours | Copycat | 639 | -36% | -45% | 19% |
| 6 hours | Not copycat | 805 | -45% | -67% | 19% |
| 24 hours | Copycat | 390 | -15% | -70% | 10% |
| 24 hours | Not copycat | 481 | -42% | -65% | 17% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 573 | -43% | -71% | -60% | -83% | -15% | -82% |
| skip: under … FOMO traders | 539 | -20% | -36% | +3840% | -68% | -60% | -84% |
| skip: top traders already selling | 503 | -22% | -37% | -49% | -68% | -68% | -85% |
| skip: coin is … min old | 311 | -4% | -8% | -19% | -30% | -9% | -55% |
| skip: market cap $… outside range | 245 | -4% | -2% | -3% | -3% | -15% | -9% |
| skip: liquidity only $… | 82 | +152% | -100% | -83% | -100% | -74% | -95% |
| skip: top traders only bought $… | 65 | -11% | -4% | -14% | -3% | -23% | -24% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: already holding it | 19 | +78% | -28% | -33% | -82% | +484% | -86% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -91% | -92% | - | - |
| skip: already up …% since the alert | 3 | +106% | -51% | -79% | -79% | -95% | -95% |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | -95% | -94% |

## Coinbase trend rules

- Not started yet.
