# Paper-trading scoreboard

Updated 2026-12-05 00:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $76.34 (-23.7%) = cash $67.30 + open coins $9.04 (started $100.00)
- Closed trades: 40 | wins 10 | open 2
- Profit: -$23.52 | average win +$8.12 | average loss -$3.49
- Profit without the single best trade: -$36.16
- How trades ended: stop loss 30, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| RETARDMAXXING | 12-05 00:40 | $4.59 | -1% |
| 8qaUqpEv | 12-05 00:40 | $4.59 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |
| 12-04 20:05 | CHAIN | -$3.53 | stop loss (-56%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |
| 12-04 21:15 | luticoin | -$2.27 | stop loss (-40%) |
| 12-04 21:25 | WAGIES | -$4.36 | stop loss (-81%) |
| 12-04 21:45 | qCAT | -$2.17 | stop loss (-42%) |
| 12-04 22:05 | $Aureus | -$2.32 | stop loss (-46%) |
| 12-05 00:15 | PI | -$3.76 | stop loss (-78%) |

**Alert scorecard** (1703 FOMO alerts logged, 42 bought; 512 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1538 | -23% | -28% | 26% | -5% | -24% |
| 6 hours | 1356 | -41% | -56% | 19% | -37% | -41% |
| 24 hours | 764 | -24% | -63% | 15% | +84% | -26% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 632 | -19% | -23% | 24% |
| 1 hour | Not trending | 906 | -26% | -35% | 27% |
| 1 hour | Graduated | 1243 | -12% | -18% | 29% |
| 1 hour | Still bonding | 295 | -70% | -100% | 12% |
| 6 hours | Trending | 560 | -36% | -48% | 19% |
| 6 hours | Not trending | 796 | -44% | -62% | 19% |
| 6 hours | Graduated | 1089 | -31% | -44% | 23% |
| 6 hours | Still bonding | 267 | -79% | -100% | 5% |
| 24 hours | Trending | 324 | -15% | -65% | 14% |
| 24 hours | Not trending | 440 | -30% | -62% | 15% |
| 24 hours | Graduated | 636 | -14% | -55% | 16% |
| 24 hours | Still bonding | 128 | -73% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 682 | -12% | -18% | 29% |
| 1 hour | Not copycat | 856 | -32% | -41% | 24% |
| 6 hours | Copycat | 595 | -36% | -46% | 19% |
| 6 hours | Not copycat | 761 | -45% | -67% | 19% |
| 24 hours | Copycat | 342 | -6% | -67% | 11% |
| 24 hours | Not copycat | 422 | -38% | -60% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 515 | -41% | -71% | -59% | -81% | -6% | -81% |
| skip: under … FOMO traders | 512 | -19% | -35% | +4063% | -67% | -58% | -83% |
| skip: top traders already selling | 434 | -28% | -40% | -49% | -68% | -64% | -79% |
| skip: coin is … min old | 281 | -4% | -10% | -19% | -31% | -3% | -53% |
| skip: market cap $… outside range | 226 | -4% | -2% | -1% | -2% | -13% | -9% |
| skip: liquidity only $… | 78 | -61% | -100% | -86% | -100% | -76% | -95% |
| skip: top traders only bought $… | 64 | -12% | -4% | -13% | -2% | -13% | -13% |
| skip: no DEX Screener price yet | 34 | - | - | - | - | - | - |
| skip: already holding it | 18 | +78% | -28% | -29% | -80% | +484% | -86% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: already up …% since the alert | 3 | +106% | -51% | -79% | -79% | -95% | -95% |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
