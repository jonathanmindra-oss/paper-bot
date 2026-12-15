# Paper-trading scoreboard

Updated 2026-12-15 05:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $46.26 (-53.7%) = cash $46.26 + open coins $0.00 (started $100.00)
- Closed trades: 194 | wins 55 | open 0
- Profit: -$53.74 | average win +$4.20 | average loss -$2.05
- Profit without the single best trade: -$66.38
- How trades ended: stop loss 138, take profit 54, time limit 2

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 15:35 | BDOG | +$2.61 | take profit (+125%) |
| 12-14 16:30 | Bobcoin | -$1.60 | stop loss (-68%) |
| 12-14 17:20 | OCAT | +$6.41 | take profit (+297%) |
| 12-14 18:55 | CBK | -$1.73 | stop loss (-66%) |
| 12-14 21:55 | PQC | -$1.88 | stop loss (-75%) |
| 12-15 02:10 | rayray | -$1.95 | stop loss (-81%) |
| 12-15 01:05 | BERD | +$3.94 | take profit (+170%) |
| 12-15 02:40 | LUCI | -$1.06 | stop loss (-41%) |
| 12-15 02:40 | CSC | +$2.52 | take profit (+105%) |
| 12-15 02:55 | meehm | +$3.02 | take profit (+120%) |

**Alert scorecard** (9947 FOMO alerts logged, 194 bought; 3717 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8915 | -23% | -30% | 26% | +11% | -24% |
| 6 hours | 8772 | -37% | -56% | 19% | -33% | -37% |
| 24 hours | 8220 | +336% | -74% | 13% | -26% | +344% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3487 | -14% | -18% | 29% |
| 1 hour | Not trending | 5419 | -29% | -41% | 23% |
| 1 hour | Graduated | 6848 | -12% | -17% | 30% |
| 1 hour | Still bonding | 2063 | -59% | -100% | 10% |
| 6 hours | Trending | 3438 | -31% | -44% | 20% |
| 6 hours | Not trending | 5325 | -41% | -65% | 18% |
| 6 hours | Graduated | 6735 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2033 | -65% | -100% | 7% |
| 24 hours | Trending | 3227 | -38% | -67% | 14% |
| 24 hours | Not trending | 4989 | +578% | -79% | 12% |
| 24 hours | Graduated | 6316 | -35% | -63% | 15% |
| 24 hours | Still bonding | 1900 | +1572% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3116 | -12% | -17% | 31% |
| 1 hour | Not copycat | 5799 | -29% | -39% | 23% |
| 6 hours | Copycat | 3083 | -29% | -43% | 22% |
| 6 hours | Not copycat | 5689 | -42% | -65% | 17% |
| 24 hours | Copycat | 2907 | -32% | -69% | 12% |
| 24 hours | Not copycat | 5313 | +538% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3717 | -19% | -32% | +441% | -67% | -45% | -84% |
| skip: only … top traders still holding | 2968 | -42% | -65% | -52% | -80% | -52% | -86% |
| skip: top traders already selling | 2782 | -24% | -41% | -43% | -69% | +1272% | -82% |
| skip: coin is … min old | 1700 | -4% | -9% | -16% | -27% | -27% | -53% |
| skip: market cap $… outside range | 884 | -4% | -1% | -10% | -6% | -12% | -17% |
| skip: liquidity only $… | 519 | -33% | -100% | -53% | -100% | -54% | -100% |
| skip: no DEX Screener price yet | 433 | - | - | - | - | - | - |
| skip: top traders only bought $… | 348 | -20% | -5% | -23% | -10% | -30% | -32% |
| skip: already holding it | 69 | +13% | -31% | -49% | -72% | -7% | -89% |
| skip: already up …% since the alert | 21 | -10% | -37% | -75% | -84% | -89% | -94% |
| skip: bought it recently | 21 | -18% | -41% | -57% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
