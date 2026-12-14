# Paper-trading scoreboard

Updated 2026-12-14 14:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.31 (-60.7%) = cash $35.76 + open coins $3.55 (started $100.00)
- Closed trades: 182 | wins 50 | open 1
- Profit: -$61.96 | average win +$4.26 | average loss -$2.08
- Profit without the single best trade: -$74.60
- How trades ended: stop loss 131, take profit 49, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SEALED | 12-14 14:20 | $2.28 | +56% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 01:45 | Calypshit | +$2.16 | take profit (+112%) |
| 12-14 11:45 | RUNEX | +$2.36 | take profit (+123%) |
| 12-14 03:00 | ANIME | +$2.41 | take profit (+125%) |
| 12-14 03:05 | CHESHIRE | -$0.96 | stop loss (-47%) |
| 12-14 05:10 | Thingy-Bob | -$0.86 | stop loss (-42%) |
| 12-14 05:35 | ECHO | +$2.13 | take profit (+110%) |
| 12-14 06:20 | INSCRIBE | -$1.56 | stop loss (-78%) |
| 12-14 07:40 | RUNE | +$2.60 | take profit (+134%) |
| 12-14 09:40 | snowball | +$1.93 | take profit (+101%) |
| 12-14 12:25 | Inscribe | +$2.63 | take profit (+128%) |

**Alert scorecard** (9382 FOMO alerts logged, 183 bought; 3465 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8448 | -23% | -29% | 26% | +11% | -24% |
| 6 hours | 8342 | -37% | -56% | 19% | -32% | -37% |
| 24 hours | 7641 | -43% | -75% | 13% | -23% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3296 | -13% | -18% | 29% |
| 1 hour | Not trending | 5148 | -29% | -41% | 23% |
| 1 hour | Graduated | 6463 | -11% | -17% | 31% |
| 1 hour | Still bonding | 1981 | -60% | -100% | 10% |
| 6 hours | Trending | 3264 | -30% | -44% | 20% |
| 6 hours | Not trending | 5074 | -41% | -65% | 18% |
| 6 hours | Graduated | 6381 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1957 | -65% | -100% | 8% |
| 24 hours | Trending | 3043 | -38% | -69% | 14% |
| 24 hours | Not trending | 4594 | -46% | -79% | 12% |
| 24 hours | Graduated | 5946 | -35% | -65% | 15% |
| 24 hours | Still bonding | 1691 | -68% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2983 | -11% | -16% | 31% |
| 1 hour | Not copycat | 5465 | -29% | -40% | 23% |
| 6 hours | Copycat | 2942 | -27% | -41% | 23% |
| 6 hours | Not copycat | 5400 | -42% | -66% | 17% |
| 24 hours | Copycat | 2723 | -31% | -70% | 12% |
| 24 hours | Not copycat | 4918 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3465 | -18% | -32% | +472% | -67% | -45% | -85% |
| skip: only … top traders still holding | 2854 | -42% | -64% | -51% | -79% | -52% | -86% |
| skip: top traders already selling | 2608 | -24% | -40% | -43% | -68% | -55% | -83% |
| skip: coin is … min old | 1607 | -3% | -9% | -16% | -26% | -26% | -53% |
| skip: market cap $… outside range | 832 | -4% | -1% | -10% | -6% | -13% | -18% |
| skip: liquidity only $… | 491 | -32% | -100% | -52% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 364 | - | - | - | - | - | - |
| skip: top traders only bought $… | 329 | -21% | -6% | -22% | -10% | -30% | -32% |
| skip: already holding it | 66 | +16% | -29% | -48% | -71% | -3% | -88% |
| skip: already up …% since the alert | 20 | -12% | -44% | -75% | -84% | -90% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -57% | -68% | -71% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
