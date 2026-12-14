# Paper-trading scoreboard

Updated 2026-12-14 12:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.86 (-64.1%) = cash $33.29 + open coins $2.57 (started $100.00)
- Closed trades: 181 | wins 49 | open 1
- Profit: -$64.59 | average win +$4.29 | average loss -$2.08
- Profit without the single best trade: -$77.23
- How trades ended: stop loss 131, take profit 48, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Inscribe | 12-14 12:15 | $2.12 | +22% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-13 23:35 | Accord | -$1.62 | stop loss (-80%) |
| 12-14 01:45 | Calypshit | +$2.16 | take profit (+112%) |
| 12-14 11:45 | RUNEX | +$2.36 | take profit (+123%) |
| 12-14 03:00 | ANIME | +$2.41 | take profit (+125%) |
| 12-14 03:05 | CHESHIRE | -$0.96 | stop loss (-47%) |
| 12-14 05:10 | Thingy-Bob | -$0.86 | stop loss (-42%) |
| 12-14 05:35 | ECHO | +$2.13 | take profit (+110%) |
| 12-14 06:20 | INSCRIBE | -$1.56 | stop loss (-78%) |
| 12-14 07:40 | RUNE | +$2.60 | take profit (+134%) |
| 12-14 09:40 | snowball | +$1.93 | take profit (+101%) |

**Alert scorecard** (9303 FOMO alerts logged, 182 bought; 3447 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8409 | -23% | -30% | 26% | +11% | -24% |
| 6 hours | 8262 | -37% | -56% | 19% | -32% | -37% |
| 24 hours | 7578 | -43% | -75% | 13% | -22% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3283 | -13% | -18% | 29% |
| 1 hour | Not trending | 5122 | -29% | -41% | 23% |
| 1 hour | Graduated | 6429 | -12% | -17% | 31% |
| 1 hour | Still bonding | 1976 | -60% | -100% | 10% |
| 6 hours | Trending | 3232 | -31% | -44% | 20% |
| 6 hours | Not trending | 5026 | -41% | -65% | 18% |
| 6 hours | Graduated | 6328 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1930 | -65% | -100% | 8% |
| 24 hours | Trending | 3020 | -38% | -69% | 14% |
| 24 hours | Not trending | 4554 | -46% | -79% | 12% |
| 24 hours | Graduated | 5912 | -35% | -65% | 15% |
| 24 hours | Still bonding | 1662 | -70% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2968 | -11% | -17% | 31% |
| 1 hour | Not copycat | 5441 | -29% | -40% | 23% |
| 6 hours | Copycat | 2921 | -27% | -41% | 23% |
| 6 hours | Not copycat | 5341 | -42% | -66% | 17% |
| 24 hours | Copycat | 2713 | -31% | -70% | 12% |
| 24 hours | Not copycat | 4865 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3447 | -18% | -32% | +477% | -68% | -45% | -85% |
| skip: only … top traders still holding | 2840 | -41% | -64% | -51% | -79% | -53% | -86% |
| skip: top traders already selling | 2577 | -24% | -40% | -43% | -69% | -55% | -83% |
| skip: coin is … min old | 1588 | -4% | -9% | -16% | -26% | -26% | -53% |
| skip: market cap $… outside range | 826 | -4% | -1% | -10% | -6% | -12% | -17% |
| skip: liquidity only $… | 486 | -32% | -100% | -52% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 361 | - | - | - | - | - | - |
| skip: top traders only bought $… | 329 | -21% | -6% | -22% | -9% | -30% | -32% |
| skip: already holding it | 66 | +15% | -31% | -48% | -74% | +0% | -87% |
| skip: already up …% since the alert | 20 | -12% | -44% | -75% | -84% | -90% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -57% | -68% | -71% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
