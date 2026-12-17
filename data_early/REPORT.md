# Paper-trading scoreboard

Updated 2026-12-17 05:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $25.72 (-74.3%) = cash $18.36 + open coins $7.36 (started $100.00)
- Closed trades: 224 | wins 60 | open 3
- Profit: -$73.35 | average win +$4.13 | average loss -$1.96
- Profit without the single best trade: -$85.99
- How trades ended: stop loss 163, take profit 59, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +14% |
| ODALL | 12-15 21:10 | $3.02 | -18% |
| REPO | 12-16 19:25 | $2.09 | -37% |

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

**Alert scorecard** (12051 FOMO alerts logged, 227 bought; 4355 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 10828 | -21% | -28% | 25% | +10% | -22% |
| 6 hours | 10608 | -35% | -54% | 19% | -27% | -35% |
| 24 hours | 9730 | +280% | -73% | 14% | -25% | +287% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4238 | -13% | -18% | 28% |
| 1 hour | Not trending | 6581 | -26% | -38% | 24% |
| 1 hour | Graduated | 8454 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2370 | -59% | -100% | 10% |
| 6 hours | Trending | 4154 | -29% | -43% | 20% |
| 6 hours | Not trending | 6445 | -38% | -62% | 18% |
| 6 hours | Graduated | 8292 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2312 | -66% | -100% | 7% |
| 24 hours | Trending | 3846 | -34% | -66% | 15% |
| 24 hours | Not trending | 5875 | +487% | -78% | 13% |
| 24 hours | Graduated | 7535 | -32% | -62% | 16% |
| 24 hours | Still bonding | 2191 | +1353% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3855 | -8% | -16% | 30% |
| 1 hour | Not copycat | 6973 | -28% | -38% | 23% |
| 6 hours | Copycat | 3807 | -23% | -40% | 22% |
| 6 hours | Not copycat | 6801 | -41% | -64% | 17% |
| 24 hours | Copycat | 3466 | -31% | -68% | 12% |
| 24 hours | Not copycat | 6264 | +453% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4355 | -18% | -30% | +375% | -62% | -44% | -82% |
| skip: only … top traders still holding | 3512 | -42% | -64% | -53% | -79% | -53% | -86% |
| skip: top traders already selling | 3397 | -18% | -40% | -36% | -67% | +1074% | -82% |
| skip: coin is … min old | 2073 | -5% | -9% | -16% | -25% | -28% | -52% |
| skip: market cap $… outside range | 1187 | -5% | -2% | -11% | -8% | -15% | -21% |
| skip: liquidity only $… | 622 | -36% | -100% | -56% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 504 | - | - | - | - | - | - |
| skip: top traders only bought $… | 384 | -15% | -5% | -21% | -11% | -33% | -36% |
| skip: already holding it | 89 | +5% | -27% | -44% | -66% | -14% | -87% |
| skip: already up …% since the alert | 23 | -10% | -37% | -73% | -77% | -87% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
