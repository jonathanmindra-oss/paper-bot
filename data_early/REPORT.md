# Paper-trading scoreboard

Updated 2026-12-04 21:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $84.73 (-15.3%) = cash $84.73 + open coins $0.00 (started $100.00)
- Closed trades: 37 | wins 10 | open 0
- Profit: -$15.27 | average win +$8.12 | average loss -$3.57
- Profit without the single best trade: -$27.91
- How trades ended: stop loss 27, take profit 10

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 13:55 | Blindbench | -$4.07 | stop loss (-59%) |
| 12-04 14:00 | AEQUOR | +$6.59 | take profit (+101%) |
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |
| 12-04 20:05 | CHAIN | -$3.53 | stop loss (-56%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |
| 12-04 19:35 | HANUKKOIN | -$2.63 | stop loss (-42%) |
| 12-04 21:15 | luticoin | -$2.27 | stop loss (-40%) |
| 12-04 21:25 | WAGIES | -$4.36 | stop loss (-81%) |

**Alert scorecard** (1550 FOMO alerts logged, 37 bought; 450 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1415 | -23% | -29% | 26% | +1% | -24% |
| 6 hours | 1239 | -40% | -55% | 20% | -33% | -41% |
| 24 hours | 593 | -44% | -62% | 16% | -81% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 583 | -19% | -23% | 25% |
| 1 hour | Not trending | 832 | -27% | -37% | 27% |
| 1 hour | Graduated | 1139 | -12% | -19% | 29% |
| 1 hour | Still bonding | 276 | -71% | -100% | 11% |
| 6 hours | Trending | 516 | -36% | -49% | 19% |
| 6 hours | Not trending | 723 | -43% | -60% | 20% |
| 6 hours | Graduated | 1005 | -31% | -44% | 23% |
| 6 hours | Still bonding | 234 | -80% | -100% | 5% |
| 24 hours | Trending | 262 | -38% | -62% | 15% |
| 24 hours | Not trending | 331 | -48% | -62% | 17% |
| 24 hours | Graduated | 505 | -37% | -54% | 17% |
| 24 hours | Still bonding | 88 | -82% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 629 | -12% | -18% | 28% |
| 1 hour | Not copycat | 786 | -33% | -42% | 24% |
| 6 hours | Copycat | 556 | -38% | -48% | 19% |
| 6 hours | Not copycat | 683 | -42% | -64% | 21% |
| 24 hours | Copycat | 246 | -54% | -67% | 11% |
| 24 hours | Not copycat | 347 | -36% | -58% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 487 | -41% | -72% | -60% | -80% | -60% | -81% |
| skip: under … FOMO traders | 450 | -20% | -37% | +4591% | -66% | -62% | -84% |
| skip: top traders already selling | 388 | -28% | -41% | -49% | -69% | -68% | -86% |
| skip: coin is … min old | 265 | -5% | -12% | -19% | -30% | -12% | -48% |
| skip: market cap $… outside range | 195 | -4% | -1% | -1% | -2% | -12% | -7% |
| skip: liquidity only $… | 67 | -67% | -100% | -83% | -100% | -84% | -95% |
| skip: top traders only bought $… | 49 | -11% | -3% | -12% | -2% | -11% | -1% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 18 | +88% | -18% | -25% | -79% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: already up …% since the alert | 3 | +192% | +192% | -79% | -79% | -95% | -95% |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |

## Coinbase trend rules

- Not started yet.
