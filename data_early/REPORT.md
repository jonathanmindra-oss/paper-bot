# Paper-trading scoreboard

Updated 2026-12-05 03:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $74.75 (-25.3%) = cash $71.11 + open coins $3.64 (started $100.00)
- Closed trades: 43 | wins 11 | open 1
- Profit: -$24.35 | average win +$7.80 | average loss -$3.44
- Profit without the single best trade: -$36.99
- How trades ended: stop loss 32, take profit 11

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| safecoin | 12-05 03:00 | $4.54 | -19% |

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

**Alert scorecard** (1866 FOMO alerts logged, 44 bought; 538 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1668 | -10% | -27% | 26% | +87% | -12% |
| 6 hours | 1436 | -41% | -55% | 19% | -37% | -41% |
| 24 hours | 861 | -29% | -67% | 14% | +73% | -31% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 659 | -16% | -23% | 25% |
| 1 hour | Not trending | 1009 | -5% | -32% | 26% |
| 1 hour | Graduated | 1357 | -8% | -18% | 29% |
| 1 hour | Still bonding | 311 | -16% | -100% | 12% |
| 6 hours | Trending | 594 | -36% | -47% | 19% |
| 6 hours | Not trending | 842 | -44% | -62% | 19% |
| 6 hours | Graduated | 1154 | -32% | -43% | 22% |
| 6 hours | Still bonding | 282 | -79% | -100% | 5% |
| 24 hours | Trending | 370 | -21% | -68% | 13% |
| 24 hours | Not trending | 491 | -35% | -66% | 14% |
| 24 hours | Graduated | 720 | -20% | -59% | 15% |
| 24 hours | Still bonding | 141 | -76% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 750 | -13% | -18% | 28% |
| 1 hour | Not copycat | 918 | -7% | -39% | 24% |
| 6 hours | Copycat | 638 | -36% | -45% | 19% |
| 6 hours | Not copycat | 798 | -45% | -67% | 19% |
| 24 hours | Copycat | 389 | -15% | -70% | 10% |
| 24 hours | Not copycat | 472 | -41% | -63% | 17% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 570 | -42% | -70% | -60% | -83% | -13% | -82% |
| skip: under … FOMO traders | 538 | -19% | -35% | +3849% | -67% | -60% | -84% |
| skip: top traders already selling | 488 | -22% | -37% | -49% | -69% | -68% | -85% |
| skip: coin is … min old | 309 | -4% | -9% | -19% | -30% | -9% | -55% |
| skip: market cap $… outside range | 243 | -4% | -2% | -2% | -3% | -15% | -9% |
| skip: liquidity only $… | 82 | +155% | -100% | -83% | -100% | -74% | -95% |
| skip: top traders only bought $… | 65 | -11% | -4% | -11% | -2% | -23% | -24% |
| skip: no DEX Screener price yet | 35 | - | - | - | - | - | - |
| skip: already holding it | 18 | +78% | -28% | -29% | -80% | +484% | -86% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -91% | -92% | - | - |
| skip: already up …% since the alert | 3 | +106% | -51% | -79% | -79% | -95% | -95% |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | -95% | -94% |

## Coinbase trend rules

- Not started yet.
