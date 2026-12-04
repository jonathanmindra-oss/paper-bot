# Paper-trading scoreboard

Updated 2026-12-04 23:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $80.24 (-19.8%) = cash $80.24 + open coins $0.00 (started $100.00)
- Closed trades: 39 | wins 10 | open 0
- Profit: -$19.76 | average win +$8.12 | average loss -$3.48
- Profit without the single best trade: -$32.40
- How trades ended: stop loss 29, take profit 10

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |
| 12-04 20:05 | CHAIN | -$3.53 | stop loss (-56%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |
| 12-04 21:15 | luticoin | -$2.27 | stop loss (-40%) |
| 12-04 21:25 | WAGIES | -$4.36 | stop loss (-81%) |
| 12-04 21:45 | qCAT | -$2.17 | stop loss (-42%) |
| 12-04 22:05 | $Aureus | -$2.32 | stop loss (-46%) |

**Alert scorecard** (1637 FOMO alerts logged, 39 bought; 494 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1478 | -23% | -29% | 26% | -5% | -24% |
| 6 hours | 1315 | -40% | -56% | 19% | -34% | -40% |
| 24 hours | 704 | -23% | -64% | 15% | +96% | -26% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 612 | -19% | -23% | 25% |
| 1 hour | Not trending | 866 | -27% | -37% | 27% |
| 1 hour | Graduated | 1188 | -12% | -19% | 29% |
| 1 hour | Still bonding | 290 | -70% | -100% | 12% |
| 6 hours | Trending | 545 | -36% | -48% | 19% |
| 6 hours | Not trending | 770 | -44% | -61% | 20% |
| 6 hours | Graduated | 1060 | -31% | -43% | 23% |
| 6 hours | Still bonding | 255 | -78% | -100% | 5% |
| 24 hours | Trending | 304 | -11% | -62% | 15% |
| 24 hours | Not trending | 400 | -33% | -64% | 15% |
| 24 hours | Graduated | 591 | -12% | -54% | 16% |
| 24 hours | Still bonding | 113 | -79% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 657 | -12% | -18% | 28% |
| 1 hour | Not copycat | 821 | -33% | -42% | 24% |
| 6 hours | Copycat | 580 | -36% | -46% | 19% |
| 6 hours | Not copycat | 735 | -44% | -67% | 20% |
| 24 hours | Copycat | 309 | -3% | -67% | 12% |
| 24 hours | Not copycat | 395 | -39% | -60% | 17% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 505 | -41% | -73% | -59% | -80% | -9% | -82% |
| skip: under … FOMO traders | 494 | -20% | -37% | +4321% | -69% | -58% | -83% |
| skip: top traders already selling | 410 | -27% | -41% | -49% | -69% | -66% | -81% |
| skip: coin is … min old | 275 | -4% | -11% | -19% | -31% | -0% | -52% |
| skip: market cap $… outside range | 212 | -4% | -2% | -1% | -2% | -13% | -8% |
| skip: liquidity only $… | 74 | -62% | -100% | -85% | -100% | -81% | -95% |
| skip: top traders only bought $… | 59 | -13% | -4% | -11% | -1% | -13% | -13% |
| skip: no DEX Screener price yet | 34 | - | - | - | - | - | - |
| skip: already holding it | 18 | +78% | -28% | -29% | -80% | +484% | -86% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: already up …% since the alert | 3 | +106% | -51% | -79% | -79% | -95% | -95% |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
