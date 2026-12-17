# Paper-trading scoreboard

Updated 2026-12-17 20:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $21.98 (-78.0%) = cash $19.45 + open coins $2.53 (started $100.00)
- Closed trades: 230 | wins 61 | open 1
- Profit: -$77.53 | average win +$4.07 | average loss -$1.93
- Profit without the single best trade: -$90.17
- How trades ended: stop loss 168, take profit 59, time limit 3

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ODALL | 12-15 21:10 | $3.02 | -16% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 00:25 | OUTBID | -$1.67 | stop loss (-83%) |
| 12-17 00:40 | lil | -$1.70 | stop loss (-85%) |
| 12-17 00:55 | 2ihr4q1G | -$1.87 | stop loss (-93%) |
| 12-17 01:45 | PQC | -$0.97 | stop loss (-48%) |
| 12-17 02:10 | Pablito | +$2.60 | take profit (+134%) |
| 12-17 02:30 | MMGA | -$1.77 | stop loss (-88%) |
| 12-17 07:05 | TOYS | -$0.87 | stop loss (-43%) |
| 12-17 14:50 | right | -$1.00 | stop loss (-49%) |
| 12-17 18:25 | SATOSHI | -$0.95 | stop loss (-46%) |
| 12-17 19:05 | pixel | -$0.95 | stop loss (-47%) |

**Alert scorecard** (12397 FOMO alerts logged, 231 bought; 4550 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11158 | -21% | -28% | 25% | +9% | -22% |
| 6 hours | 11010 | -35% | -54% | 19% | -28% | -35% |
| 24 hours | 10398 | +260% | -72% | 14% | -27% | +266% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4324 | -13% | -18% | 28% |
| 1 hour | Not trending | 6825 | -26% | -39% | 24% |
| 1 hour | Graduated | 8666 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2488 | -58% | -100% | 10% |
| 6 hours | Trending | 4287 | -30% | -43% | 20% |
| 6 hours | Not trending | 6714 | -39% | -63% | 18% |
| 6 hours | Graduated | 8563 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2443 | -65% | -100% | 7% |
| 24 hours | Trending | 4061 | -35% | -65% | 15% |
| 24 hours | Not trending | 6328 | +449% | -77% | 13% |
| 24 hours | Graduated | 8119 | -32% | -62% | 16% |
| 24 hours | Still bonding | 2275 | +1300% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3919 | -9% | -16% | 30% |
| 1 hour | Not copycat | 7239 | -28% | -38% | 23% |
| 6 hours | Copycat | 3894 | -24% | -40% | 22% |
| 6 hours | Not copycat | 7116 | -41% | -64% | 17% |
| 24 hours | Copycat | 3739 | -33% | -67% | 12% |
| 24 hours | Not copycat | 6659 | +424% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4550 | -18% | -30% | +357% | -61% | -43% | -80% |
| skip: only … top traders still holding | 3641 | -41% | -65% | -53% | -80% | -53% | -86% |
| skip: top traders already selling | 3478 | -18% | -40% | -36% | -67% | +997% | -82% |
| skip: coin is … min old | 2136 | -5% | -9% | -16% | -25% | -28% | -51% |
| skip: market cap $… outside range | 1210 | -5% | -2% | -11% | -8% | -16% | -23% |
| skip: liquidity only $… | 644 | -36% | -100% | -55% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 507 | - | - | - | - | - | - |
| skip: top traders only bought $… | 404 | -16% | -5% | -21% | -12% | -30% | -35% |
| skip: already holding it | 89 | +5% | -27% | -44% | -65% | -18% | -87% |
| skip: already up …% since the alert | 24 | -12% | -37% | -70% | -76% | -87% | -92% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
