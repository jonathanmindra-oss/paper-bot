# Paper-trading scoreboard

Updated 2026-12-11 23:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $36.45 (-63.5%) = cash $30.78 + open coins $5.67 (started $100.00)
- Closed trades: 146 | wins 36 | open 2
- Profit: -$64.35 | average win +$5.05 | average loss -$2.24
- Profit without the single best trade: -$76.99
- How trades ended: stop loss 109, take profit 36, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | +31% |
| HASHCOVER | 12-11 23:15 | $2.14 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 23:45 | 3RD | -$1.31 | stop loss (-55%) |
| 12-11 00:35 | BDY | -$1.04 | stop loss (-45%) |
| 12-11 00:50 | VOICES | -$1.25 | stop loss (-54%) |
| 12-11 03:35 | Sasha | +$2.12 | take profit (+104%) |
| 12-11 05:05 | keith | -$1.01 | stop loss (-44%) |
| 12-11 13:50 | LIMINAL | -$1.31 | stop loss (-59%) |
| 12-11 17:00 | BfYb7sdw | +$2.17 | take profit (+110%) |
| 12-11 18:35 | Rent | -$1.70 | stop loss (-78%) |
| 12-11 19:25 | TENSO | -$1.27 | stop loss (-60%) |
| 12-11 21:00 | METH | +$2.30 | take profit (+119%) |

**Alert scorecard** (7252 FOMO alerts logged, 148 bought; 2651 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 6614 | -21% | -30% | 26% | +19% | -22% |
| 6 hours | 6421 | -36% | -55% | 19% | -33% | -37% |
| 24 hours | 5744 | -39% | -75% | 14% | -17% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2617 | -13% | -20% | 28% |
| 1 hour | Not trending | 3993 | -27% | -40% | 24% |
| 1 hour | Graduated | 5131 | -11% | -17% | 30% |
| 1 hour | Still bonding | 1479 | -56% | -100% | 10% |
| 6 hours | Trending | 2559 | -31% | -47% | 20% |
| 6 hours | Not trending | 3858 | -40% | -63% | 18% |
| 6 hours | Graduated | 4975 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1442 | -65% | -100% | 8% |
| 24 hours | Trending | 2260 | -32% | -68% | 15% |
| 24 hours | Not trending | 3480 | -43% | -79% | 13% |
| 24 hours | Graduated | 4446 | -31% | -63% | 16% |
| 24 hours | Still bonding | 1294 | -65% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2486 | -11% | -17% | 31% |
| 1 hour | Not copycat | 4128 | -28% | -41% | 22% |
| 6 hours | Copycat | 2419 | -26% | -42% | 23% |
| 6 hours | Not copycat | 4002 | -43% | -66% | 16% |
| 24 hours | Copycat | 2086 | -24% | -70% | 14% |
| 24 hours | Not copycat | 3658 | -47% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2651 | -20% | -33% | +635% | -67% | -44% | -86% |
| skip: only … top traders still holding | 2237 | -39% | -65% | -53% | -79% | -49% | -87% |
| skip: top traders already selling | 2046 | -24% | -40% | -42% | -68% | -51% | -82% |
| skip: coin is … min old | 1250 | -5% | -9% | -15% | -25% | -20% | -52% |
| skip: market cap $… outside range | 649 | -4% | -2% | -9% | -6% | -17% | -13% |
| skip: liquidity only $… | 377 | -20% | -100% | -42% | -100% | -43% | -100% |
| skip: top traders only bought $… | 255 | -19% | -5% | -22% | -8% | -27% | -27% |
| skip: no DEX Screener price yet | 200 | - | - | - | - | - | - |
| skip: already holding it | 50 | +30% | -36% | -45% | -76% | +6% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 16 | -20% | -58% | -77% | -80% | -87% | -92% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -89% | -90% | -86% | -95% |

## Coinbase trend rules

- Not started yet.
