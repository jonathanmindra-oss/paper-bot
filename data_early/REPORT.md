# Paper-trading scoreboard

Updated 2026-12-09 08:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $43.50 (-56.5%) = cash $38.30 + open coins $5.20 (started $100.00)
- Closed trades: 107 | wins 26 | open 2
- Profit: -$55.56 | average win +$5.81 | average loss -$2.55
- Profit without the single best trade: -$68.20
- How trades ended: stop loss 81, take profit 26

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -10% |
| Gilbert | 12-09 08:40 | $2.67 | -21% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-08 19:35 | seih88Pk | -$1.99 | stop loss (-63%) |
| 12-08 20:25 | INU | +$2.90 | take profit (+100%) |
| 12-09 03:20 | GIRO | -$1.43 | stop loss (-44%) |
| 12-09 05:45 | cpRAGK3Y | -$1.64 | stop loss (-52%) |
| 12-09 06:25 | LDR | -$1.83 | stop loss (-60%) |
| 12-09 06:55 | ®️ | -$1.56 | stop loss (-53%) |
| 12-09 07:10 | ₿ | -$1.41 | stop loss (-50%) |
| 12-09 08:20 | W&K | +$3.50 | take profit (+134%) |
| 12-09 08:20 | ASAMI | -$1.40 | stop loss (-52%) |
| 12-09 08:35 | ASAMI | -$1.31 | stop loss (-47%) |

**Alert scorecard** (4938 FOMO alerts logged, 109 bought; 1760 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4518 | -21% | -32% | 25% | +28% | -22% |
| 6 hours | 4411 | -37% | -56% | 19% | -37% | -37% |
| 24 hours | 3956 | -38% | -75% | 14% | -6% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1783 | -14% | -22% | 27% |
| 1 hour | Not trending | 2735 | -25% | -43% | 23% |
| 1 hour | Graduated | 3527 | -11% | -20% | 29% |
| 1 hour | Still bonding | 991 | -54% | -100% | 10% |
| 6 hours | Trending | 1754 | -32% | -46% | 19% |
| 6 hours | Not trending | 2657 | -41% | -65% | 19% |
| 6 hours | Graduated | 3453 | -29% | -42% | 22% |
| 6 hours | Still bonding | 958 | -67% | -100% | 6% |
| 24 hours | Trending | 1557 | -30% | -67% | 16% |
| 24 hours | Not trending | 2399 | -44% | -79% | 13% |
| 24 hours | Graduated | 3104 | -32% | -63% | 16% |
| 24 hours | Still bonding | 852 | -62% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1720 | -10% | -17% | 31% |
| 1 hour | Not copycat | 2798 | -27% | -44% | 21% |
| 6 hours | Copycat | 1676 | -26% | -39% | 24% |
| 6 hours | Not copycat | 2735 | -44% | -68% | 16% |
| 24 hours | Copycat | 1559 | -28% | -67% | 14% |
| 24 hours | Not copycat | 2397 | -45% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1760 | -20% | -34% | +980% | -68% | -59% | -87% |
| skip: only … top traders still holding | 1552 | -40% | -67% | -55% | -80% | -50% | -88% |
| skip: top traders already selling | 1354 | -25% | -43% | -42% | -70% | -49% | -83% |
| skip: coin is … min old | 882 | -6% | -10% | -17% | -26% | -25% | -53% |
| skip: market cap $… outside range | 423 | -4% | -2% | -5% | -3% | -13% | -12% |
| skip: liquidity only $… | 251 | -1% | -100% | -52% | -100% | -39% | -100% |
| skip: top traders only bought $… | 163 | -19% | -5% | -19% | -9% | -25% | -28% |
| skip: no DEX Screener price yet | 135 | - | - | - | - | - | - |
| skip: already holding it | 39 | +43% | -23% | -45% | -76% | +16% | -89% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -81% | -92% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
