# Paper-trading scoreboard

Updated 2026-12-15 13:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $47.19 (-52.8%) = cash $42.06 + open coins $5.13 (started $100.00)
- Closed trades: 195 | wins 55 | open 1
- Profit: -$55.26 | average win +$4.20 | average loss -$2.05
- Profit without the single best trade: -$67.90
- How trades ended: stop loss 139, take profit 54, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| KESTREL | 12-15 13:10 | $2.68 | +92% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 16:30 | Bobcoin | -$1.60 | stop loss (-68%) |
| 12-14 17:20 | OCAT | +$6.41 | take profit (+297%) |
| 12-14 18:55 | CBK | -$1.73 | stop loss (-66%) |
| 12-14 21:55 | PQC | -$1.88 | stop loss (-75%) |
| 12-15 02:10 | rayray | -$1.95 | stop loss (-81%) |
| 12-15 01:05 | BERD | +$3.94 | take profit (+170%) |
| 12-15 02:40 | LUCI | -$1.06 | stop loss (-41%) |
| 12-15 02:40 | CSC | +$2.52 | take profit (+105%) |
| 12-15 02:55 | meehm | +$3.02 | take profit (+120%) |
| 12-15 10:20 | edgekit | -$1.52 | stop loss (-54%) |

**Alert scorecard** (10051 FOMO alerts logged, 196 bought; 3758 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9013 | -23% | -29% | 26% | +11% | -24% |
| 6 hours | 8962 | -37% | -56% | 19% | -34% | -38% |
| 24 hours | 8435 | +326% | -74% | 13% | -27% | +334% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3521 | -14% | -18% | 29% |
| 1 hour | Not trending | 5483 | -29% | -41% | 23% |
| 1 hour | Graduated | 6920 | -12% | -17% | 30% |
| 1 hour | Still bonding | 2089 | -60% | -100% | 10% |
| 6 hours | Trending | 3500 | -31% | -45% | 20% |
| 6 hours | Not trending | 5453 | -41% | -65% | 18% |
| 6 hours | Graduated | 6881 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2077 | -66% | -100% | 7% |
| 24 hours | Trending | 3295 | -37% | -67% | 14% |
| 24 hours | Not trending | 5136 | +560% | -79% | 12% |
| 24 hours | Graduated | 6450 | -35% | -63% | 15% |
| 24 hours | Still bonding | 1981 | +1505% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3137 | -12% | -17% | 31% |
| 1 hour | Not copycat | 5876 | -29% | -39% | 23% |
| 6 hours | Copycat | 3127 | -28% | -43% | 22% |
| 6 hours | Not copycat | 5835 | -42% | -66% | 17% |
| 24 hours | Copycat | 2979 | -32% | -69% | 12% |
| 24 hours | Not copycat | 5456 | +522% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3758 | -19% | -32% | +427% | -66% | -44% | -84% |
| skip: only … top traders still holding | 3008 | -42% | -66% | -52% | -80% | -53% | -87% |
| skip: top traders already selling | 2791 | -25% | -41% | -43% | -69% | +1239% | -82% |
| skip: coin is … min old | 1717 | -4% | -9% | -16% | -26% | -27% | -53% |
| skip: market cap $… outside range | 902 | -4% | -1% | -10% | -6% | -11% | -16% |
| skip: liquidity only $… | 526 | -34% | -100% | -55% | -100% | -54% | -100% |
| skip: no DEX Screener price yet | 436 | - | - | - | - | - | - |
| skip: top traders only bought $… | 355 | -21% | -5% | -23% | -10% | -31% | -34% |
| skip: already holding it | 70 | +13% | -29% | -49% | -72% | -11% | -88% |
| skip: already up …% since the alert | 21 | -10% | -37% | -74% | -80% | -89% | -94% |
| skip: bought it recently | 21 | -18% | -41% | -57% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
