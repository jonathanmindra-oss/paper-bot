# Paper-trading scoreboard

Updated 2026-12-05 02:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $77.24 (-22.8%) = cash $74.00 + open coins $3.24 (started $100.00)
- Closed trades: 42 | wins 11 | open 1
- Profit: -$21.28 | average win +$7.80 | average loss -$3.46
- Profit without the single best trade: -$33.92
- How trades ended: stop loss 31, take profit 11

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 56A4As1E | 12-05 01:55 | $4.72 | -31% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 20:05 | CHAIN | -$3.53 | stop loss (-56%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |
| 12-04 21:15 | luticoin | -$2.27 | stop loss (-40%) |
| 12-04 21:25 | WAGIES | -$4.36 | stop loss (-81%) |
| 12-04 21:45 | qCAT | -$2.17 | stop loss (-42%) |
| 12-04 22:05 | $Aureus | -$2.32 | stop loss (-46%) |
| 12-05 00:15 | PI | -$3.76 | stop loss (-78%) |
| 12-05 00:55 | RETARDMAXXING | -$2.37 | stop loss (-51%) |
| 12-05 00:45 | 8qaUqpEv | +$4.61 | take profit (+105%) |

**Alert scorecard** (1799 FOMO alerts logged, 43 bought; 523 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1624 | -9% | -26% | 26% | +91% | -11% |
| 6 hours | 1404 | -41% | -56% | 19% | -37% | -41% |
| 24 hours | 841 | -28% | -67% | 14% | +84% | -30% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 651 | -16% | -22% | 25% |
| 1 hour | Not trending | 973 | -4% | -31% | 26% |
| 1 hour | Graduated | 1317 | -7% | -18% | 29% |
| 1 hour | Still bonding | 307 | -15% | -100% | 12% |
| 6 hours | Trending | 578 | -37% | -49% | 18% |
| 6 hours | Not trending | 826 | -44% | -62% | 19% |
| 6 hours | Graduated | 1129 | -32% | -44% | 22% |
| 6 hours | Still bonding | 275 | -79% | -100% | 5% |
| 24 hours | Trending | 366 | -21% | -68% | 13% |
| 24 hours | Not trending | 475 | -33% | -65% | 15% |
| 24 hours | Graduated | 704 | -19% | -58% | 15% |
| 24 hours | Still bonding | 137 | -75% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 719 | -12% | -18% | 28% |
| 1 hour | Not copycat | 905 | -6% | -39% | 24% |
| 6 hours | Copycat | 623 | -37% | -47% | 19% |
| 6 hours | Not copycat | 781 | -45% | -67% | 19% |
| 24 hours | Copycat | 379 | -13% | -70% | 10% |
| 24 hours | Not copycat | 462 | -40% | -62% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 549 | -42% | -71% | -60% | -83% | -10% | -81% |
| skip: under … FOMO traders | 523 | -19% | -35% | +3884% | -69% | -59% | -83% |
| skip: top traders already selling | 458 | -21% | -36% | -50% | -70% | -68% | -85% |
| skip: coin is … min old | 300 | -4% | -10% | -19% | -30% | -7% | -54% |
| skip: market cap $… outside range | 240 | -4% | -2% | -2% | -3% | -14% | -9% |
| skip: liquidity only $… | 80 | +158% | -100% | -86% | -100% | -74% | -95% |
| skip: top traders only bought $… | 65 | -11% | -4% | -11% | -2% | -21% | -24% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: already holding it | 18 | +78% | -28% | -29% | -80% | +484% | -86% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: already up …% since the alert | 3 | +106% | -51% | -79% | -79% | -95% | -95% |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
