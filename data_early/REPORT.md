# Paper-trading scoreboard

Updated 2026-12-15 17:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $48.16 (-51.8%) = cash $45.67 + open coins $2.49 (started $100.00)
- Closed trades: 196 | wins 56 | open 1
- Profit: -$51.41 | average win +$4.20 | average loss -$2.05
- Profit without the single best trade: -$64.05
- How trades ended: stop loss 139, take profit 55, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SMALLFRY | 12-15 17:15 | $2.92 | -14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 17:20 | OCAT | +$6.41 | take profit (+297%) |
| 12-14 18:55 | CBK | -$1.73 | stop loss (-66%) |
| 12-14 21:55 | PQC | -$1.88 | stop loss (-75%) |
| 12-15 02:10 | rayray | -$1.95 | stop loss (-81%) |
| 12-15 01:05 | BERD | +$3.94 | take profit (+170%) |
| 12-15 02:40 | LUCI | -$1.06 | stop loss (-41%) |
| 12-15 02:40 | CSC | +$2.52 | take profit (+105%) |
| 12-15 02:55 | meehm | +$3.02 | take profit (+120%) |
| 12-15 10:20 | edgekit | -$1.52 | stop loss (-54%) |
| 12-15 13:30 | KESTREL | +$3.85 | take profit (+148%) |

**Alert scorecard** (10162 FOMO alerts logged, 197 bought; 3800 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9101 | -23% | -29% | 26% | +13% | -24% |
| 6 hours | 9002 | -37% | -56% | 19% | -34% | -37% |
| 24 hours | 8575 | +321% | -74% | 14% | -28% | +329% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3570 | -14% | -18% | 29% |
| 1 hour | Not trending | 5522 | -29% | -41% | 23% |
| 1 hour | Graduated | 6994 | -12% | -16% | 30% |
| 1 hour | Still bonding | 2103 | -60% | -100% | 10% |
| 6 hours | Trending | 3516 | -31% | -44% | 20% |
| 6 hours | Not trending | 5477 | -41% | -65% | 18% |
| 6 hours | Graduated | 6911 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2087 | -66% | -100% | 7% |
| 24 hours | Trending | 3351 | -36% | -67% | 15% |
| 24 hours | Not trending | 5215 | +552% | -79% | 13% |
| 24 hours | Graduated | 6574 | -34% | -63% | 16% |
| 24 hours | Still bonding | 1997 | +1492% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3170 | -12% | -17% | 31% |
| 1 hour | Not copycat | 5931 | -29% | -39% | 23% |
| 6 hours | Copycat | 3133 | -28% | -43% | 22% |
| 6 hours | Not copycat | 5869 | -42% | -65% | 17% |
| 24 hours | Copycat | 3025 | -33% | -69% | 12% |
| 24 hours | Not copycat | 5550 | +514% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3800 | -19% | -32% | +426% | -66% | -44% | -84% |
| skip: only … top traders still holding | 3033 | -42% | -66% | -52% | -80% | -53% | -87% |
| skip: top traders already selling | 2811 | -25% | -41% | -43% | -69% | +1219% | -82% |
| skip: coin is … min old | 1737 | -4% | -9% | -16% | -26% | -27% | -53% |
| skip: market cap $… outside range | 931 | -4% | -1% | -10% | -6% | -10% | -16% |
| skip: liquidity only $… | 531 | -32% | -100% | -55% | -100% | -52% | -100% |
| skip: no DEX Screener price yet | 445 | - | - | - | - | - | - |
| skip: top traders only bought $… | 357 | -22% | -6% | -23% | -10% | -31% | -32% |
| skip: already holding it | 70 | +13% | -29% | -48% | -72% | -13% | -88% |
| skip: already up …% since the alert | 21 | -10% | -37% | -74% | -80% | -89% | -94% |
| skip: bought it recently | 21 | -18% | -41% | -57% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
