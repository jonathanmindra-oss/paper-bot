# Paper-trading scoreboard

Updated 2026-12-17 06:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $25.66 (-74.3%) = cash $17.56 + open coins $8.10 (started $100.00)
- Closed trades: 225 | wins 60 | open 3
- Profit: -$74.24 | average win +$4.13 | average loss -$1.95
- Profit without the single best trade: -$86.88
- How trades ended: stop loss 164, take profit 59, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +14% |
| ODALL | 12-15 21:10 | $3.02 | -10% |
| TOYS | 12-17 06:15 | $2.00 | -10% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-16 21:00 | 🛡️ | -$1.38 | stop loss (-61%) |
| 12-16 23:35 | BOOMER | -$0.91 | stop loss (-41%) |
| 12-16 22:25 | REVV | -$0.95 | stop loss (-43%) |
| 12-16 23:15 | XingXing | -$1.77 | stop loss (-85%) |
| 12-17 00:25 | OUTBID | -$1.67 | stop loss (-83%) |
| 12-17 00:40 | lil | -$1.70 | stop loss (-85%) |
| 12-17 00:55 | 2ihr4q1G | -$1.87 | stop loss (-93%) |
| 12-17 01:45 | PQC | -$0.97 | stop loss (-48%) |
| 12-17 02:10 | Pablito | +$2.60 | take profit (+134%) |
| 12-17 02:30 | MMGA | -$1.77 | stop loss (-88%) |

**Alert scorecard** (12073 FOMO alerts logged, 228 bought; 4367 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 10853 | -21% | -28% | 25% | +10% | -22% |
| 6 hours | 10636 | -35% | -54% | 19% | -27% | -35% |
| 24 hours | 9771 | +279% | -73% | 14% | -25% | +285% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4244 | -13% | -18% | 28% |
| 1 hour | Not trending | 6600 | -26% | -38% | 24% |
| 1 hour | Graduated | 8471 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2378 | -59% | -100% | 10% |
| 6 hours | Trending | 4161 | -30% | -43% | 20% |
| 6 hours | Not trending | 6466 | -38% | -62% | 18% |
| 6 hours | Graduated | 8314 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2318 | -66% | -100% | 7% |
| 24 hours | Trending | 3859 | -34% | -66% | 15% |
| 24 hours | Not trending | 5903 | +484% | -78% | 13% |
| 24 hours | Graduated | 7568 | -32% | -62% | 16% |
| 24 hours | Still bonding | 2199 | +1348% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3867 | -8% | -16% | 30% |
| 1 hour | Not copycat | 6986 | -28% | -38% | 23% |
| 6 hours | Copycat | 3809 | -23% | -40% | 22% |
| 6 hours | Not copycat | 6827 | -41% | -64% | 17% |
| 24 hours | Copycat | 3489 | -31% | -68% | 12% |
| 24 hours | Not copycat | 6282 | +451% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4367 | -18% | -30% | +373% | -62% | -44% | -82% |
| skip: only … top traders still holding | 3517 | -42% | -64% | -53% | -79% | -53% | -86% |
| skip: top traders already selling | 3408 | -18% | -40% | -36% | -67% | +1067% | -82% |
| skip: coin is … min old | 2077 | -5% | -9% | -16% | -25% | -28% | -52% |
| skip: market cap $… outside range | 1188 | -5% | -2% | -11% | -8% | -15% | -21% |
| skip: liquidity only $… | 622 | -36% | -100% | -56% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 504 | - | - | - | - | - | - |
| skip: top traders only bought $… | 384 | -15% | -5% | -21% | -11% | -33% | -36% |
| skip: already holding it | 89 | +5% | -27% | -45% | -66% | -14% | -87% |
| skip: already up …% since the alert | 23 | -10% | -37% | -73% | -77% | -87% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
