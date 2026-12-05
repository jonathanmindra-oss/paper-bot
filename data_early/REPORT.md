# Paper-trading scoreboard

Updated 2026-12-05 03:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $74.51 (-25.5%) = cash $64.51 + open coins $10.00 (started $100.00)
- Closed trades: 44 | wins 11 | open 2
- Profit: -$26.41 | average win +$7.80 | average loss -$3.40
- Profit without the single best trade: -$39.05
- How trades ended: stop loss 33, take profit 11

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| safecoin | 12-05 03:00 | $4.54 | +40% |
| DOOMO | 12-05 03:20 | $4.54 | -19% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |
| 12-04 21:15 | luticoin | -$2.27 | stop loss (-40%) |
| 12-04 21:25 | WAGIES | -$4.36 | stop loss (-81%) |
| 12-04 21:45 | qCAT | -$2.17 | stop loss (-42%) |
| 12-04 22:05 | $Aureus | -$2.32 | stop loss (-46%) |
| 12-05 00:15 | PI | -$3.76 | stop loss (-78%) |
| 12-05 00:55 | RETARDMAXXING | -$2.37 | stop loss (-51%) |
| 12-05 00:45 | 8qaUqpEv | +$4.61 | take profit (+105%) |
| 12-05 02:40 | 56A4As1E | -$3.07 | stop loss (-64%) |
| 12-05 03:30 | i=nu | -$2.06 | stop loss (-44%) |

**Alert scorecard** (1907 FOMO alerts logged, 46 bought; 541 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1707 | -10% | -27% | 25% | +87% | -13% |
| 6 hours | 1451 | -41% | -56% | 19% | -40% | -41% |
| 24 hours | 882 | -30% | -68% | 14% | +56% | -32% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 675 | -16% | -23% | 25% |
| 1 hour | Not trending | 1032 | -7% | -32% | 26% |
| 1 hour | Graduated | 1388 | -9% | -18% | 29% |
| 1 hour | Still bonding | 319 | -18% | -100% | 12% |
| 6 hours | Trending | 602 | -36% | -47% | 19% |
| 6 hours | Not trending | 849 | -45% | -62% | 19% |
| 6 hours | Graduated | 1166 | -32% | -43% | 22% |
| 6 hours | Still bonding | 285 | -79% | -100% | 5% |
| 24 hours | Trending | 383 | -23% | -69% | 13% |
| 24 hours | Not trending | 499 | -36% | -66% | 14% |
| 24 hours | Graduated | 733 | -21% | -60% | 15% |
| 24 hours | Still bonding | 149 | -76% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 767 | -14% | -18% | 28% |
| 1 hour | Not copycat | 940 | -8% | -40% | 24% |
| 6 hours | Copycat | 642 | -37% | -46% | 19% |
| 6 hours | Not copycat | 809 | -45% | -67% | 19% |
| 24 hours | Copycat | 393 | -15% | -70% | 10% |
| 24 hours | Not copycat | 489 | -42% | -66% | 17% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 574 | -43% | -71% | -60% | -83% | -16% | -82% |
| skip: under … FOMO traders | 541 | -19% | -36% | +3763% | -69% | -60% | -84% |
| skip: top traders already selling | 511 | -23% | -38% | -49% | -68% | -68% | -85% |
| skip: coin is … min old | 314 | -4% | -8% | -19% | -30% | -11% | -55% |
| skip: market cap $… outside range | 247 | -4% | -2% | -3% | -3% | -15% | -9% |
| skip: liquidity only $… | 82 | +152% | -100% | -83% | -100% | -72% | -95% |
| skip: top traders only bought $… | 66 | -11% | -4% | -14% | -3% | -23% | -24% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: already holding it | 19 | +78% | -28% | -33% | -82% | +339% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 4 | -19% | -21% | -61% | -49% | -95% | -94% |
| skip: already up …% since the alert | 3 | +106% | -51% | -76% | -70% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
