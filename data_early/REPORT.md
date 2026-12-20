# Paper-trading scoreboard

Updated 2026-12-20 22:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $19.85 (-80.1%) = cash $15.97 + open coins $3.88 (started $100.00)
- Closed trades: 280 | wins 73 | open 1
- Profit: -$82.03 | average win +$3.94 | average loss -$1.79
- Profit without the single best trade: -$94.67
- How trades ended: stop loss 205, take profit 71, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| InkLaunch | 12-20 22:35 | $2.00 | +95% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-20 07:40 | RENTR | +$3.24 | take profit (+167%) |
| 12-20 09:00 | MULLIGAN | -$1.63 | stop loss (-81%) |
| 12-20 09:20 | coin | -$1.67 | stop loss (-83%) |
| 12-20 11:25 | 総 | +$2.55 | take profit (+132%) |
| 12-20 13:10 | DOR | -$1.62 | stop loss (-81%) |
| 12-20 16:30 | NISEAI | +$10.83 | take profit (+555%) |
| 12-20 18:00 | R3D | -$0.88 | stop loss (-43%) |
| 12-20 18:50 | RUNES | +$2.21 | take profit (+115%) |
| 12-20 21:25 | BITCOIN | -$0.89 | stop loss (-43%) |
| 12-20 21:35 | Hoppy | +$2.27 | take profit (+118%) |

**Alert scorecard** (14577 FOMO alerts logged, 281 bought; 5694 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 13167 | -21% | -28% | 26% | +6% | -22% |
| 6 hours | 13005 | -34% | -54% | 19% | -21% | -34% |
| 24 hours | 12474 | +214% | -72% | 15% | -11% | +219% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 15 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5114 | -11% | -18% | 29% |
| 1 hour | Not trending | 8044 | -28% | -39% | 23% |
| 1 hour | Graduated | 10232 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2931 | -61% | -100% | 10% |
| 6 hours | Trending | 5037 | -26% | -41% | 21% |
| 6 hours | Not trending | 7959 | -39% | -63% | 18% |
| 6 hours | Graduated | 10091 | -25% | -38% | 23% |
| 6 hours | Still bonding | 2910 | -66% | -100% | 7% |
| 24 hours | Trending | 4838 | -26% | -64% | 17% |
| 24 hours | Not trending | 7627 | +367% | -78% | 13% |
| 24 hours | Graduated | 9685 | -27% | -61% | 17% |
| 24 hours | Still bonding | 2785 | +1052% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4418 | -11% | -17% | 30% |
| 1 hour | Not copycat | 8749 | -27% | -35% | 23% |
| 6 hours | Copycat | 4376 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8629 | -39% | -62% | 18% |
| 24 hours | Copycat | 4282 | -32% | -66% | 13% |
| 24 hours | Not copycat | 8192 | +342% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5694 | -17% | -28% | +279% | -59% | -43% | -77% |
| skip: only … top traders still holding | 4334 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 4006 | -17% | -39% | -35% | -67% | +834% | -81% |
| skip: coin is … min old | 2624 | -4% | -9% | -14% | -23% | -25% | -48% |
| skip: market cap $… outside range | 1294 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 803 | -42% | -100% | -55% | -100% | -23% | -100% |
| skip: no DEX Screener price yet | 567 | - | - | - | - | - | - |
| skip: top traders only bought $… | 484 | -18% | -6% | -22% | -13% | -28% | -38% |
| skip: already holding it | 110 | +6% | -29% | -20% | -59% | +7% | -86% |
| skip: bought it recently | 32 | -3% | -30% | -41% | -56% | -44% | -82% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
