# Paper-trading scoreboard

Updated 2026-12-15 01:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $43.35 (-56.7%) = cash $41.34 + open coins $2.01 (started $100.00)
- Closed trades: 190 | wins 53 | open 1
- Profit: -$56.27 | average win +$4.26 | average loss -$2.06
- Profit without the single best trade: -$68.91
- How trades ended: stop loss 136, take profit 52, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| rayray | 12-15 00:35 | $2.39 | -15% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 09:40 | snowball | +$1.93 | take profit (+101%) |
| 12-14 12:25 | Inscribe | +$2.63 | take profit (+128%) |
| 12-14 15:10 | SEALED | -$0.96 | stop loss (-41%) |
| 12-14 15:20 | BDOG | -$1.10 | stop loss (-49%) |
| 12-14 15:35 | BDOG | +$2.61 | take profit (+125%) |
| 12-14 16:30 | Bobcoin | -$1.60 | stop loss (-68%) |
| 12-14 17:20 | OCAT | +$6.41 | take profit (+297%) |
| 12-14 18:55 | CBK | -$1.73 | stop loss (-66%) |
| 12-14 21:55 | PQC | -$1.88 | stop loss (-75%) |
| 12-15 01:05 | BERD | +$3.94 | take profit (+170%) |

**Alert scorecard** (9869 FOMO alerts logged, 191 bought; 3675 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8828 | -23% | -29% | 26% | +10% | -24% |
| 6 hours | 8663 | -37% | -56% | 19% | -33% | -37% |
| 24 hours | 8091 | +343% | -74% | 13% | -25% | +351% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3453 | -14% | -18% | 29% |
| 1 hour | Not trending | 5366 | -29% | -41% | 23% |
| 1 hour | Graduated | 6779 | -12% | -17% | 30% |
| 1 hour | Still bonding | 2045 | -59% | -100% | 10% |
| 6 hours | Trending | 3390 | -31% | -45% | 20% |
| 6 hours | Not trending | 5264 | -41% | -65% | 18% |
| 6 hours | Graduated | 6641 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2018 | -65% | -100% | 7% |
| 24 hours | Trending | 3199 | -37% | -68% | 14% |
| 24 hours | Not trending | 4888 | +592% | -79% | 12% |
| 24 hours | Graduated | 6262 | -35% | -64% | 15% |
| 24 hours | Still bonding | 1825 | +1640% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3100 | -12% | -17% | 31% |
| 1 hour | Not copycat | 5728 | -29% | -39% | 23% |
| 6 hours | Copycat | 3042 | -28% | -43% | 22% |
| 6 hours | Not copycat | 5621 | -42% | -65% | 17% |
| 24 hours | Copycat | 2874 | -32% | -69% | 12% |
| 24 hours | Not copycat | 5217 | +549% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3675 | -19% | -32% | +448% | -67% | -44% | -84% |
| skip: only … top traders still holding | 2954 | -42% | -65% | -52% | -80% | -52% | -86% |
| skip: top traders already selling | 2753 | -24% | -41% | -44% | -69% | +1296% | -82% |
| skip: coin is … min old | 1689 | -4% | -9% | -16% | -26% | -26% | -53% |
| skip: market cap $… outside range | 881 | -4% | -1% | -10% | -6% | -12% | -17% |
| skip: liquidity only $… | 510 | -32% | -100% | -54% | -100% | -54% | -100% |
| skip: no DEX Screener price yet | 428 | - | - | - | - | - | - |
| skip: top traders only bought $… | 346 | -21% | -6% | -22% | -10% | -30% | -32% |
| skip: already holding it | 69 | +13% | -31% | -49% | -72% | -6% | -89% |
| skip: already up …% since the alert | 20 | -12% | -44% | -75% | -84% | -90% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -57% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
