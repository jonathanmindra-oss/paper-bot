# Paper-trading scoreboard

Updated 2026-12-08 18:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $51.80 (-48.2%) = cash $43.20 + open coins $8.60 (started $100.00)
- Closed trades: 95 | wins 24 | open 3
- Profit: -$46.54 | average win +$6.03 | average loss -$2.69
- Profit without the single best trade: -$59.18
- How trades ended: stop loss 71, take profit 24

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -1% |
| URANUS | 12-08 11:00 | $3.58 | -31% |
| ECCHI | 12-08 18:20 | $3.21 | -14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 22:15 | AXOLOTL | +$5.17 | take profit (+152%) |
| 12-07 23:00 | PERIJOVE | -$1.85 | stop loss (-47%) |
| 12-08 02:30 | XStrategy | +$3.64 | take profit (+105%) |
| 12-08 01:50 | ballhog | +$3.89 | take profit (+112%) |
| 12-08 02:00 | CALLHOUSE | -$2.55 | stop loss (-65%) |
| 12-08 04:45 | T37 | -$1.80 | stop loss (-45%) |
| 12-08 08:25 | USFF | -$3.79 | stop loss (-99%) |
| 12-08 16:30 | ICG | -$2.13 | stop loss (-59%) |
| 12-08 17:20 | SHIPORDIE | -$2.06 | stop loss (-59%) |
| 12-08 17:35 | 401k | -$2.08 | stop loss (-62%) |

**Alert scorecard** (4476 FOMO alerts logged, 98 bought; 1549 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4103 | -19% | -31% | 25% | +30% | -21% |
| 6 hours | 4015 | -37% | -56% | 19% | -34% | -37% |
| 24 hours | 3525 | -37% | -74% | 14% | -3% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1611 | -14% | -22% | 27% |
| 1 hour | Not trending | 2492 | -23% | -41% | 24% |
| 1 hour | Graduated | 3191 | -10% | -18% | 29% |
| 1 hour | Still bonding | 912 | -52% | -100% | 10% |
| 6 hours | Trending | 1587 | -31% | -45% | 20% |
| 6 hours | Not trending | 2428 | -41% | -65% | 19% |
| 6 hours | Graduated | 3137 | -29% | -41% | 23% |
| 6 hours | Still bonding | 878 | -67% | -100% | 6% |
| 24 hours | Trending | 1381 | -29% | -66% | 15% |
| 24 hours | Not trending | 2144 | -43% | -79% | 13% |
| 24 hours | Graduated | 2768 | -32% | -62% | 16% |
| 24 hours | Still bonding | 757 | -59% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1595 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2508 | -26% | -45% | 21% |
| 6 hours | Copycat | 1573 | -27% | -39% | 25% |
| 6 hours | Not copycat | 2442 | -44% | -69% | 15% |
| 24 hours | Copycat | 1399 | -27% | -66% | 13% |
| 24 hours | Not copycat | 2126 | -45% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1549 | -20% | -36% | +1131% | -69% | -60% | -86% |
| skip: only … top traders still holding | 1427 | -40% | -69% | -55% | -81% | -48% | -88% |
| skip: top traders already selling | 1184 | -24% | -42% | -42% | -71% | -50% | -82% |
| skip: coin is … min old | 810 | -6% | -10% | -17% | -25% | -24% | -53% |
| skip: market cap $… outside range | 405 | -3% | -2% | -5% | -3% | -13% | -13% |
| skip: liquidity only $… | 227 | +11% | -100% | -48% | -100% | -31% | -100% |
| skip: top traders only bought $… | 149 | -19% | -5% | -19% | -9% | -23% | -26% |
| skip: no DEX Screener price yet | 112 | - | - | - | - | - | - |
| skip: already holding it | 37 | +45% | -23% | -44% | -76% | -2% | -92% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -77% | -87% |
| skip: already up …% since the alert | 8 | +10% | -58% | -83% | -89% | -91% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
