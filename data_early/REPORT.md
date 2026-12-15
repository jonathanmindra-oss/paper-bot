# Paper-trading scoreboard

Updated 2026-12-15 02:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.74 (-58.3%) = cash $39.27 + open coins $2.47 (started $100.00)
- Closed trades: 191 | wins 53 | open 1
- Profit: -$58.22 | average win +$4.26 | average loss -$2.06
- Profit without the single best trade: -$70.86
- How trades ended: stop loss 137, take profit 52, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| LUCI | 12-15 02:25 | $2.51 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 12:25 | Inscribe | +$2.63 | take profit (+128%) |
| 12-14 15:10 | SEALED | -$0.96 | stop loss (-41%) |
| 12-14 15:20 | BDOG | -$1.10 | stop loss (-49%) |
| 12-14 15:35 | BDOG | +$2.61 | take profit (+125%) |
| 12-14 16:30 | Bobcoin | -$1.60 | stop loss (-68%) |
| 12-14 17:20 | OCAT | +$6.41 | take profit (+297%) |
| 12-14 18:55 | CBK | -$1.73 | stop loss (-66%) |
| 12-14 21:55 | PQC | -$1.88 | stop loss (-75%) |
| 12-15 02:10 | rayray | -$1.95 | stop loss (-81%) |
| 12-15 01:05 | BERD | +$3.94 | take profit (+170%) |

**Alert scorecard** (9886 FOMO alerts logged, 192 bought; 3677 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8845 | -23% | -29% | 26% | +11% | -24% |
| 6 hours | 8680 | -37% | -56% | 19% | -33% | -37% |
| 24 hours | 8113 | +342% | -74% | 13% | -25% | +350% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3459 | -14% | -18% | 29% |
| 1 hour | Not trending | 5377 | -29% | -41% | 23% |
| 1 hour | Graduated | 6792 | -12% | -17% | 30% |
| 1 hour | Still bonding | 2049 | -59% | -100% | 10% |
| 6 hours | Trending | 3395 | -31% | -44% | 20% |
| 6 hours | Not trending | 5276 | -41% | -65% | 18% |
| 6 hours | Graduated | 6654 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2022 | -65% | -100% | 7% |
| 24 hours | Trending | 3208 | -37% | -68% | 14% |
| 24 hours | Not trending | 4901 | +590% | -79% | 12% |
| 24 hours | Graduated | 6275 | -35% | -64% | 15% |
| 24 hours | Still bonding | 1834 | +1631% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3105 | -12% | -17% | 31% |
| 1 hour | Not copycat | 5740 | -29% | -39% | 23% |
| 6 hours | Copycat | 3044 | -28% | -43% | 22% |
| 6 hours | Not copycat | 5636 | -42% | -65% | 17% |
| 24 hours | Copycat | 2879 | -32% | -69% | 12% |
| 24 hours | Not copycat | 5234 | +547% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3677 | -19% | -32% | +447% | -67% | -44% | -84% |
| skip: only … top traders still holding | 2959 | -42% | -65% | -52% | -80% | -52% | -86% |
| skip: top traders already selling | 2760 | -24% | -41% | -44% | -69% | +1292% | -82% |
| skip: coin is … min old | 1691 | -4% | -9% | -16% | -26% | -26% | -53% |
| skip: market cap $… outside range | 882 | -4% | -1% | -10% | -6% | -12% | -17% |
| skip: liquidity only $… | 510 | -33% | -100% | -53% | -100% | -54% | -100% |
| skip: no DEX Screener price yet | 429 | - | - | - | - | - | - |
| skip: top traders only bought $… | 346 | -21% | -6% | -23% | -10% | -30% | -32% |
| skip: already holding it | 69 | +13% | -31% | -49% | -72% | -6% | -89% |
| skip: already up …% since the alert | 20 | -12% | -44% | -75% | -84% | -90% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -57% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
