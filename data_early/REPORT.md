# Paper-trading scoreboard

Updated 2026-12-11 20:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $34.64 (-65.4%) = cash $30.62 + open coins $4.02 (started $100.00)
- Closed trades: 145 | wins 35 | open 1
- Profit: -$66.65 | average win +$5.13 | average loss -$2.24
- Profit without the single best trade: -$79.29
- How trades ended: stop loss 109, take profit 35, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | +48% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 22:55 | 5TPuT3xi | -$0.98 | stop loss (-43%) |
| 12-10 23:45 | 3RD | -$1.31 | stop loss (-55%) |
| 12-11 00:35 | BDY | -$1.04 | stop loss (-45%) |
| 12-11 00:50 | VOICES | -$1.25 | stop loss (-54%) |
| 12-11 03:35 | Sasha | +$2.12 | take profit (+104%) |
| 12-11 05:05 | keith | -$1.01 | stop loss (-44%) |
| 12-11 13:50 | LIMINAL | -$1.31 | stop loss (-59%) |
| 12-11 17:00 | BfYb7sdw | +$2.17 | take profit (+110%) |
| 12-11 18:35 | Rent | -$1.70 | stop loss (-78%) |
| 12-11 19:25 | TENSO | -$1.27 | stop loss (-60%) |

**Alert scorecard** (7093 FOMO alerts logged, 146 bought; 2623 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 6515 | -21% | -30% | 26% | +19% | -22% |
| 6 hours | 6290 | -36% | -55% | 19% | -33% | -36% |
| 24 hours | 5617 | -38% | -74% | 14% | -16% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2583 | -13% | -20% | 28% |
| 1 hour | Not trending | 3928 | -27% | -41% | 24% |
| 1 hour | Graduated | 5044 | -11% | -17% | 30% |
| 1 hour | Still bonding | 1467 | -56% | -100% | 10% |
| 6 hours | Trending | 2498 | -30% | -45% | 20% |
| 6 hours | Not trending | 3788 | -40% | -64% | 18% |
| 6 hours | Graduated | 4879 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1407 | -65% | -100% | 8% |
| 24 hours | Trending | 2202 | -30% | -67% | 15% |
| 24 hours | Not trending | 3411 | -43% | -79% | 13% |
| 24 hours | Graduated | 4344 | -30% | -63% | 16% |
| 24 hours | Still bonding | 1269 | -65% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2448 | -10% | -17% | 31% |
| 1 hour | Not copycat | 4067 | -28% | -41% | 22% |
| 6 hours | Copycat | 2362 | -26% | -42% | 24% |
| 6 hours | Not copycat | 3928 | -42% | -65% | 16% |
| 24 hours | Copycat | 2056 | -23% | -69% | 14% |
| 24 hours | Not copycat | 3561 | -47% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2623 | -19% | -32% | +645% | -67% | -43% | -86% |
| skip: only … top traders still holding | 2189 | -40% | -66% | -53% | -80% | -48% | -87% |
| skip: top traders already selling | 1993 | -24% | -40% | -41% | -67% | -50% | -82% |
| skip: coin is … min old | 1230 | -5% | -9% | -15% | -25% | -20% | -52% |
| skip: market cap $… outside range | 634 | -4% | -1% | -8% | -6% | -16% | -13% |
| skip: liquidity only $… | 375 | -20% | -100% | -42% | -100% | -42% | -100% |
| skip: top traders only bought $… | 252 | -19% | -5% | -21% | -7% | -27% | -27% |
| skip: no DEX Screener price yet | 185 | - | - | - | - | - | - |
| skip: already holding it | 50 | +30% | -36% | -45% | -76% | +2% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 15 | -15% | -51% | -77% | -80% | -87% | -92% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -89% | -90% | -86% | -95% |

## Coinbase trend rules

- Not started yet.
