# Paper-trading scoreboard

Updated 2026-12-15 01:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $40.28 (-59.7%) = cash $35.01 + open coins $5.27 (started $100.00)
- Closed trades: 189 | wins 52 | open 2
- Profit: -$60.21 | average win +$4.26 | average loss -$2.06
- Profit without the single best trade: -$72.85
- How trades ended: stop loss 136, take profit 51, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| rayray | 12-15 00:35 | $2.39 | +23% |
| BERD | 12-15 01:00 | $2.39 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 07:40 | RUNE | +$2.60 | take profit (+134%) |
| 12-14 09:40 | snowball | +$1.93 | take profit (+101%) |
| 12-14 12:25 | Inscribe | +$2.63 | take profit (+128%) |
| 12-14 15:10 | SEALED | -$0.96 | stop loss (-41%) |
| 12-14 15:20 | BDOG | -$1.10 | stop loss (-49%) |
| 12-14 15:35 | BDOG | +$2.61 | take profit (+125%) |
| 12-14 16:30 | Bobcoin | -$1.60 | stop loss (-68%) |
| 12-14 17:20 | OCAT | +$6.41 | take profit (+297%) |
| 12-14 18:55 | CBK | -$1.73 | stop loss (-66%) |
| 12-14 21:55 | PQC | -$1.88 | stop loss (-75%) |

**Alert scorecard** (9842 FOMO alerts logged, 191 bought; 3664 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8800 | -23% | -29% | 26% | +10% | -24% |
| 6 hours | 8622 | -37% | -56% | 19% | -33% | -37% |
| 24 hours | 8053 | +345% | -74% | 13% | -24% | +353% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3445 | -14% | -19% | 29% |
| 1 hour | Not trending | 5346 | -29% | -41% | 23% |
| 1 hour | Graduated | 6756 | -12% | -17% | 30% |
| 1 hour | Still bonding | 2040 | -59% | -100% | 10% |
| 6 hours | Trending | 3371 | -31% | -44% | 20% |
| 6 hours | Not trending | 5242 | -41% | -65% | 18% |
| 6 hours | Graduated | 6613 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2005 | -65% | -100% | 7% |
| 24 hours | Trending | 3187 | -37% | -68% | 14% |
| 24 hours | Not trending | 4862 | +595% | -79% | 13% |
| 24 hours | Graduated | 6239 | -35% | -64% | 15% |
| 24 hours | Still bonding | 1810 | +1654% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3093 | -12% | -17% | 31% |
| 1 hour | Not copycat | 5707 | -29% | -39% | 23% |
| 6 hours | Copycat | 3030 | -28% | -42% | 22% |
| 6 hours | Not copycat | 5592 | -42% | -65% | 17% |
| 24 hours | Copycat | 2860 | -32% | -69% | 12% |
| 24 hours | Not copycat | 5193 | +552% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3664 | -19% | -32% | +450% | -67% | -44% | -84% |
| skip: only … top traders still holding | 2952 | -42% | -65% | -52% | -80% | -52% | -86% |
| skip: top traders already selling | 2740 | -24% | -41% | -44% | -69% | +1304% | -82% |
| skip: coin is … min old | 1684 | -4% | -9% | -16% | -26% | -26% | -53% |
| skip: market cap $… outside range | 878 | -4% | -1% | -10% | -5% | -12% | -17% |
| skip: liquidity only $… | 509 | -34% | -100% | -53% | -100% | -53% | -100% |
| skip: no DEX Screener price yet | 428 | - | - | - | - | - | - |
| skip: top traders only bought $… | 343 | -21% | -6% | -22% | -10% | -30% | -32% |
| skip: already holding it | 69 | +13% | -32% | -49% | -72% | -6% | -89% |
| skip: already up …% since the alert | 20 | -12% | -44% | -75% | -84% | -90% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -57% | -68% | -71% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
