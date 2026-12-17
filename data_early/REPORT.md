# Paper-trading scoreboard

Updated 2026-12-17 02:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $26.20 (-73.8%) = cash $18.36 + open coins $7.84 (started $100.00)
- Closed trades: 224 | wins 60 | open 3
- Profit: -$73.35 | average win +$4.13 | average loss -$1.96
- Profit without the single best trade: -$85.99
- How trades ended: stop loss 163, take profit 59, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +14% |
| ODALL | 12-15 21:10 | $3.02 | -12% |
| REPO | 12-16 19:25 | $2.09 | -22% |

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

**Alert scorecard** (11922 FOMO alerts logged, 227 bought; 4292 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 10690 | -21% | -28% | 25% | +11% | -22% |
| 6 hours | 10424 | -35% | -54% | 19% | -26% | -35% |
| 24 hours | 9586 | +285% | -73% | 13% | -25% | +292% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4183 | -13% | -18% | 28% |
| 1 hour | Not trending | 6498 | -26% | -38% | 24% |
| 1 hour | Graduated | 8352 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2334 | -59% | -100% | 10% |
| 6 hours | Trending | 4073 | -29% | -43% | 20% |
| 6 hours | Not trending | 6342 | -38% | -62% | 18% |
| 6 hours | Graduated | 8135 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2285 | -66% | -100% | 7% |
| 24 hours | Trending | 3785 | -34% | -66% | 15% |
| 24 hours | Not trending | 5792 | +494% | -78% | 13% |
| 24 hours | Graduated | 7404 | -32% | -62% | 15% |
| 24 hours | Still bonding | 2178 | +1362% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3818 | -8% | -15% | 30% |
| 1 hour | Not copycat | 6872 | -28% | -38% | 23% |
| 6 hours | Copycat | 3747 | -23% | -40% | 22% |
| 6 hours | Not copycat | 6677 | -41% | -63% | 17% |
| 24 hours | Copycat | 3402 | -31% | -68% | 12% |
| 24 hours | Not copycat | 6184 | +459% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4292 | -18% | -30% | +380% | -63% | -46% | -83% |
| skip: only … top traders still holding | 3454 | -42% | -64% | -53% | -79% | -53% | -86% |
| skip: top traders already selling | 3346 | -18% | -39% | -36% | -67% | +1091% | -82% |
| skip: coin is … min old | 2064 | -5% | -9% | -16% | -26% | -28% | -52% |
| skip: market cap $… outside range | 1179 | -5% | -2% | -11% | -8% | -13% | -19% |
| skip: liquidity only $… | 619 | -36% | -100% | -53% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 504 | - | - | - | - | - | - |
| skip: top traders only bought $… | 384 | -16% | -5% | -21% | -11% | -33% | -36% |
| skip: already holding it | 89 | +5% | -27% | -43% | -66% | -14% | -87% |
| skip: already up …% since the alert | 23 | -10% | -37% | -73% | -77% | -87% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
