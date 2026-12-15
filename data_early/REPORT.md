# Paper-trading scoreboard

Updated 2026-12-15 02:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $45.02 (-55.0%) = cash $40.65 + open coins $4.37 (started $100.00)
- Closed trades: 193 | wins 54 | open 1
- Profit: -$56.76 | average win +$4.23 | average loss -$2.05
- Profit without the single best trade: -$69.40
- How trades ended: stop loss 138, take profit 53, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| meehm | 12-15 02:40 | $2.59 | +69% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 15:20 | BDOG | -$1.10 | stop loss (-49%) |
| 12-14 15:35 | BDOG | +$2.61 | take profit (+125%) |
| 12-14 16:30 | Bobcoin | -$1.60 | stop loss (-68%) |
| 12-14 17:20 | OCAT | +$6.41 | take profit (+297%) |
| 12-14 18:55 | CBK | -$1.73 | stop loss (-66%) |
| 12-14 21:55 | PQC | -$1.88 | stop loss (-75%) |
| 12-15 02:10 | rayray | -$1.95 | stop loss (-81%) |
| 12-15 01:05 | BERD | +$3.94 | take profit (+170%) |
| 12-15 02:40 | LUCI | -$1.06 | stop loss (-41%) |
| 12-15 02:40 | CSC | +$2.52 | take profit (+105%) |

**Alert scorecard** (9903 FOMO alerts logged, 194 bought; 3680 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8857 | -23% | -29% | 26% | +11% | -24% |
| 6 hours | 8701 | -37% | -56% | 19% | -33% | -37% |
| 24 hours | 8124 | +341% | -74% | 13% | -25% | +349% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3465 | -14% | -18% | 29% |
| 1 hour | Not trending | 5383 | -29% | -41% | 23% |
| 1 hour | Graduated | 6803 | -12% | -17% | 30% |
| 1 hour | Still bonding | 2050 | -59% | -100% | 10% |
| 6 hours | Trending | 3402 | -31% | -44% | 20% |
| 6 hours | Not trending | 5290 | -41% | -65% | 18% |
| 6 hours | Graduated | 6675 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2022 | -65% | -100% | 7% |
| 24 hours | Trending | 3213 | -37% | -68% | 14% |
| 24 hours | Not trending | 4907 | +589% | -79% | 12% |
| 24 hours | Graduated | 6281 | -35% | -64% | 15% |
| 24 hours | Still bonding | 1839 | +1627% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3108 | -12% | -17% | 31% |
| 1 hour | Not copycat | 5749 | -29% | -39% | 23% |
| 6 hours | Copycat | 3048 | -28% | -43% | 22% |
| 6 hours | Not copycat | 5653 | -42% | -65% | 17% |
| 24 hours | Copycat | 2879 | -32% | -69% | 12% |
| 24 hours | Not copycat | 5245 | +546% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3680 | -19% | -32% | +446% | -67% | -44% | -84% |
| skip: only … top traders still holding | 2962 | -42% | -65% | -52% | -80% | -52% | -86% |
| skip: top traders already selling | 2763 | -24% | -41% | -43% | -69% | +1290% | -82% |
| skip: coin is … min old | 1696 | -4% | -9% | -16% | -26% | -26% | -53% |
| skip: market cap $… outside range | 882 | -4% | -1% | -10% | -6% | -12% | -17% |
| skip: liquidity only $… | 511 | -33% | -100% | -53% | -100% | -54% | -100% |
| skip: no DEX Screener price yet | 430 | - | - | - | - | - | - |
| skip: top traders only bought $… | 346 | -21% | -6% | -23% | -10% | -30% | -32% |
| skip: already holding it | 69 | +13% | -31% | -49% | -72% | -7% | -89% |
| skip: already up …% since the alert | 21 | -12% | -44% | -75% | -84% | -90% | -94% |
| skip: bought it recently | 21 | -19% | -42% | -57% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
