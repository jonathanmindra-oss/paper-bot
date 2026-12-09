# Paper-trading scoreboard

Updated 2026-12-09 08:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $45.35 (-54.6%) = cash $39.53 + open coins $5.82 (started $100.00)
- Closed trades: 106 | wins 26 | open 2
- Profit: -$54.25 | average win +$5.81 | average loss -$2.57
- Profit without the single best trade: -$66.89
- How trades ended: stop loss 80, take profit 26

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -10% |
| ASAMI | 12-09 08:30 | $2.75 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-08 18:50 | ECCHI | -$1.33 | stop loss (-40%) |
| 12-08 19:35 | seih88Pk | -$1.99 | stop loss (-63%) |
| 12-08 20:25 | INU | +$2.90 | take profit (+100%) |
| 12-09 03:20 | GIRO | -$1.43 | stop loss (-44%) |
| 12-09 05:45 | cpRAGK3Y | -$1.64 | stop loss (-52%) |
| 12-09 06:25 | LDR | -$1.83 | stop loss (-60%) |
| 12-09 06:55 | ®️ | -$1.56 | stop loss (-53%) |
| 12-09 07:10 | ₿ | -$1.41 | stop loss (-50%) |
| 12-09 08:20 | W&K | +$3.50 | take profit (+134%) |
| 12-09 08:20 | ASAMI | -$1.40 | stop loss (-52%) |

**Alert scorecard** (4924 FOMO alerts logged, 108 bought; 1760 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4509 | -21% | -32% | 25% | +27% | -22% |
| 6 hours | 4402 | -37% | -56% | 19% | -37% | -37% |
| 24 hours | 3954 | -38% | -75% | 14% | -6% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1780 | -14% | -22% | 27% |
| 1 hour | Not trending | 2729 | -25% | -42% | 23% |
| 1 hour | Graduated | 3521 | -11% | -20% | 29% |
| 1 hour | Still bonding | 988 | -54% | -100% | 10% |
| 6 hours | Trending | 1751 | -32% | -46% | 19% |
| 6 hours | Not trending | 2651 | -41% | -65% | 19% |
| 6 hours | Graduated | 3445 | -29% | -42% | 22% |
| 6 hours | Still bonding | 957 | -67% | -100% | 6% |
| 24 hours | Trending | 1557 | -30% | -67% | 16% |
| 24 hours | Not trending | 2397 | -44% | -79% | 13% |
| 24 hours | Graduated | 3103 | -32% | -63% | 16% |
| 24 hours | Still bonding | 851 | -62% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1715 | -10% | -17% | 31% |
| 1 hour | Not copycat | 2794 | -27% | -44% | 21% |
| 6 hours | Copycat | 1673 | -26% | -39% | 24% |
| 6 hours | Not copycat | 2729 | -44% | -68% | 16% |
| 24 hours | Copycat | 1559 | -28% | -67% | 14% |
| 24 hours | Not copycat | 2395 | -45% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1760 | -20% | -34% | +981% | -68% | -59% | -87% |
| skip: only … top traders still holding | 1548 | -40% | -67% | -55% | -80% | -50% | -88% |
| skip: top traders already selling | 1347 | -25% | -43% | -42% | -70% | -49% | -83% |
| skip: coin is … min old | 881 | -6% | -10% | -17% | -26% | -25% | -53% |
| skip: market cap $… outside range | 422 | -4% | -2% | -5% | -3% | -13% | -12% |
| skip: liquidity only $… | 251 | -1% | -100% | -52% | -100% | -39% | -100% |
| skip: top traders only bought $… | 163 | -19% | -5% | -19% | -9% | -25% | -28% |
| skip: no DEX Screener price yet | 135 | - | - | - | - | - | - |
| skip: already holding it | 39 | +42% | -30% | -45% | -76% | +16% | -89% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -81% | -92% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
