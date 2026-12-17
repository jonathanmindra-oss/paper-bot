# Paper-trading scoreboard

Updated 2026-12-17 01:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $25.42 (-74.6%) = cash $17.53 + open coins $7.89 (started $100.00)
- Closed trades: 222 | wins 59 | open 3
- Profit: -$74.18 | average win +$4.15 | average loss -$1.96
- Profit without the single best trade: -$86.82
- How trades ended: stop loss 162, take profit 58, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +13% |
| ODALL | 12-15 21:10 | $3.02 | -14% |
| REPO | 12-16 19:25 | $2.09 | -16% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-16 20:00 | Moneycoin | -$0.90 | stop loss (-42%) |
| 12-16 19:45 | BEANIE | +$3.07 | take profit (+152%) |
| 12-16 21:00 | 🛡️ | -$1.38 | stop loss (-61%) |
| 12-16 23:35 | BOOMER | -$0.91 | stop loss (-41%) |
| 12-16 22:25 | REVV | -$0.95 | stop loss (-43%) |
| 12-16 23:15 | XingXing | -$1.77 | stop loss (-85%) |
| 12-17 00:25 | OUTBID | -$1.67 | stop loss (-83%) |
| 12-17 00:40 | lil | -$1.70 | stop loss (-85%) |
| 12-17 00:55 | 2ihr4q1G | -$1.87 | stop loss (-93%) |
| 12-17 01:45 | PQC | -$0.97 | stop loss (-48%) |

**Alert scorecard** (11876 FOMO alerts logged, 225 bought; 4277 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 10648 | -21% | -28% | 26% | +11% | -22% |
| 6 hours | 10364 | -35% | -54% | 19% | -26% | -35% |
| 24 hours | 9545 | +286% | -73% | 14% | -24% | +293% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4168 | -13% | -18% | 28% |
| 1 hour | Not trending | 6471 | -26% | -38% | 24% |
| 1 hour | Graduated | 8325 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2319 | -59% | -100% | 10% |
| 6 hours | Trending | 4043 | -29% | -43% | 20% |
| 6 hours | Not trending | 6312 | -38% | -62% | 18% |
| 6 hours | Graduated | 8093 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2267 | -66% | -100% | 7% |
| 24 hours | Trending | 3766 | -34% | -66% | 15% |
| 24 hours | Not trending | 5770 | +496% | -78% | 13% |
| 24 hours | Graduated | 7367 | -32% | -62% | 16% |
| 24 hours | Still bonding | 2174 | +1364% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3811 | -8% | -15% | 31% |
| 1 hour | Not copycat | 6837 | -28% | -38% | 23% |
| 6 hours | Copycat | 3727 | -23% | -40% | 22% |
| 6 hours | Not copycat | 6637 | -41% | -64% | 17% |
| 24 hours | Copycat | 3373 | -31% | -68% | 12% |
| 24 hours | Not copycat | 6172 | +460% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4277 | -18% | -30% | +381% | -63% | -46% | -83% |
| skip: only … top traders still holding | 3442 | -42% | -64% | -53% | -79% | -53% | -86% |
| skip: top traders already selling | 3335 | -18% | -39% | -36% | -67% | +1096% | -82% |
| skip: coin is … min old | 2056 | -5% | -9% | -16% | -26% | -28% | -52% |
| skip: market cap $… outside range | 1172 | -5% | -2% | -11% | -8% | -13% | -19% |
| skip: liquidity only $… | 614 | -35% | -100% | -53% | -100% | -50% | -100% |
| skip: no DEX Screener price yet | 504 | - | - | - | - | - | - |
| skip: top traders only bought $… | 383 | -16% | -5% | -21% | -11% | -33% | -36% |
| skip: already holding it | 89 | +6% | -25% | -44% | -66% | -14% | -87% |
| skip: already up …% since the alert | 23 | -10% | -37% | -73% | -77% | -87% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
