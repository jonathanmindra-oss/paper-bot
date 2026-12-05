# Paper-trading scoreboard

Updated 2026-12-05 02:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $81.34 (-18.7%) = cash $74.00 + open coins $7.34 (started $100.00)
- Closed trades: 42 | wins 11 | open 1
- Profit: -$21.28 | average win +$7.80 | average loss -$3.46
- Profit without the single best trade: -$33.92
- How trades ended: stop loss 31, take profit 11

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 56A4As1E | 12-05 01:55 | $4.72 | +56% |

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

**Alert scorecard** (1789 FOMO alerts logged, 43 bought; 521 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1613 | -9% | -27% | 26% | +91% | -12% |
| 6 hours | 1397 | -41% | -57% | 19% | -37% | -42% |
| 24 hours | 827 | -27% | -66% | 14% | +84% | -29% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 647 | -16% | -23% | 25% |
| 1 hour | Not trending | 966 | -4% | -32% | 26% |
| 1 hour | Graduated | 1306 | -8% | -18% | 29% |
| 1 hour | Still bonding | 307 | -15% | -100% | 12% |
| 6 hours | Trending | 573 | -37% | -49% | 18% |
| 6 hours | Not trending | 824 | -45% | -62% | 19% |
| 6 hours | Graduated | 1122 | -32% | -44% | 22% |
| 6 hours | Still bonding | 275 | -79% | -100% | 5% |
| 24 hours | Trending | 362 | -20% | -68% | 14% |
| 24 hours | Not trending | 465 | -33% | -64% | 15% |
| 24 hours | Graduated | 691 | -18% | -57% | 15% |
| 24 hours | Still bonding | 136 | -75% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 711 | -13% | -18% | 28% |
| 1 hour | Not copycat | 902 | -6% | -40% | 24% |
| 6 hours | Copycat | 617 | -37% | -48% | 19% |
| 6 hours | Not copycat | 780 | -45% | -67% | 19% |
| 24 hours | Copycat | 371 | -12% | -69% | 11% |
| 24 hours | Not copycat | 456 | -40% | -63% | 17% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 543 | -42% | -71% | -60% | -83% | -10% | -81% |
| skip: under … FOMO traders | 521 | -19% | -35% | +3893% | -69% | -59% | -83% |
| skip: top traders already selling | 458 | -22% | -36% | -50% | -70% | -67% | -84% |
| skip: coin is … min old | 297 | -5% | -12% | -20% | -31% | -6% | -54% |
| skip: market cap $… outside range | 239 | -4% | -2% | -2% | -3% | -14% | -9% |
| skip: liquidity only $… | 80 | +158% | -100% | -86% | -100% | -74% | -95% |
| skip: top traders only bought $… | 65 | -12% | -4% | -11% | -1% | -20% | -24% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: already holding it | 18 | +78% | -28% | -29% | -80% | +484% | -86% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: already up …% since the alert | 3 | +106% | -51% | -79% | -79% | -95% | -95% |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
