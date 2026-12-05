# Paper-trading scoreboard

Updated 2026-12-05 00:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $78.72 (-21.3%) = cash $78.72 + open coins $0.00 (started $100.00)
- Closed trades: 42 | wins 11 | open 0
- Profit: -$21.28 | average win +$7.80 | average loss -$3.46
- Profit without the single best trade: -$33.92
- How trades ended: stop loss 31, take profit 11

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

**Alert scorecard** (1714 FOMO alerts logged, 42 bought; 519 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1561 | -23% | -27% | 26% | -5% | -24% |
| 6 hours | 1363 | -41% | -56% | 19% | -37% | -41% |
| 24 hours | 771 | -24% | -64% | 15% | +84% | -27% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 638 | -19% | -23% | 24% |
| 1 hour | Not trending | 923 | -26% | -33% | 27% |
| 1 hour | Graduated | 1263 | -12% | -18% | 29% |
| 1 hour | Still bonding | 298 | -70% | -100% | 12% |
| 6 hours | Trending | 564 | -36% | -49% | 18% |
| 6 hours | Not trending | 799 | -44% | -61% | 19% |
| 6 hours | Graduated | 1095 | -32% | -44% | 22% |
| 6 hours | Still bonding | 268 | -79% | -100% | 5% |
| 24 hours | Trending | 330 | -16% | -66% | 14% |
| 24 hours | Not trending | 441 | -31% | -62% | 15% |
| 24 hours | Graduated | 642 | -14% | -55% | 16% |
| 24 hours | Still bonding | 129 | -74% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 693 | -12% | -18% | 28% |
| 1 hour | Not copycat | 868 | -32% | -40% | 24% |
| 6 hours | Copycat | 598 | -36% | -47% | 19% |
| 6 hours | Not copycat | 765 | -45% | -67% | 19% |
| 24 hours | Copycat | 345 | -7% | -67% | 11% |
| 24 hours | Not copycat | 426 | -38% | -61% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 519 | -19% | -34% | +4043% | -67% | -58% | -83% |
| skip: only … top traders still holding | 517 | -41% | -71% | -59% | -81% | -7% | -81% |
| skip: top traders already selling | 439 | -28% | -40% | -49% | -69% | -65% | -81% |
| skip: coin is … min old | 282 | -5% | -10% | -19% | -31% | -3% | -53% |
| skip: market cap $… outside range | 228 | -4% | -2% | -1% | -2% | -13% | -9% |
| skip: liquidity only $… | 78 | -61% | -100% | -86% | -100% | -76% | -95% |
| skip: top traders only bought $… | 64 | -12% | -4% | -13% | -2% | -13% | -13% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: already holding it | 18 | +78% | -28% | -29% | -80% | +484% | -86% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: already up …% since the alert | 3 | +106% | -51% | -79% | -79% | -95% | -95% |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
