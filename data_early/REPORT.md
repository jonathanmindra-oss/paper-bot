# Paper-trading scoreboard

Updated 2026-12-14 17:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $36.96 (-63.0%) = cash $34.77 + open coins $2.19 (started $100.00)
- Closed trades: 186 | wins 51 | open 1
- Profit: -$63.01 | average win +$4.22 | average loss -$2.06
- Profit without the single best trade: -$75.65
- How trades ended: stop loss 134, take profit 50, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| OCAT | 12-14 17:15 | $2.22 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 05:10 | Thingy-Bob | -$0.86 | stop loss (-42%) |
| 12-14 05:35 | ECHO | +$2.13 | take profit (+110%) |
| 12-14 06:20 | INSCRIBE | -$1.56 | stop loss (-78%) |
| 12-14 07:40 | RUNE | +$2.60 | take profit (+134%) |
| 12-14 09:40 | snowball | +$1.93 | take profit (+101%) |
| 12-14 12:25 | Inscribe | +$2.63 | take profit (+128%) |
| 12-14 15:10 | SEALED | -$0.96 | stop loss (-41%) |
| 12-14 15:20 | BDOG | -$1.10 | stop loss (-49%) |
| 12-14 15:35 | BDOG | +$2.61 | take profit (+125%) |
| 12-14 16:30 | Bobcoin | -$1.60 | stop loss (-68%) |

**Alert scorecard** (9484 FOMO alerts logged, 187 bought; 3530 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8539 | -23% | -30% | 26% | +11% | -24% |
| 6 hours | 8409 | -37% | -56% | 19% | -32% | -37% |
| 24 hours | 7723 | +361% | -75% | 13% | -23% | +370% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3338 | -13% | -18% | 29% |
| 1 hour | Not trending | 5197 | -29% | -41% | 23% |
| 1 hour | Graduated | 6544 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1991 | -60% | -100% | 10% |
| 6 hours | Trending | 3283 | -30% | -44% | 20% |
| 6 hours | Not trending | 5122 | -41% | -65% | 18% |
| 6 hours | Graduated | 6429 | -28% | -40% | 22% |
| 6 hours | Still bonding | 1976 | -65% | -100% | 8% |
| 24 hours | Trending | 3068 | -38% | -69% | 14% |
| 24 hours | Not trending | 4651 | +625% | -79% | 13% |
| 24 hours | Graduated | 6003 | -36% | -65% | 15% |
| 24 hours | Still bonding | 1716 | +1750% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3014 | -11% | -17% | 31% |
| 1 hour | Not copycat | 5525 | -29% | -40% | 23% |
| 6 hours | Copycat | 2968 | -28% | -41% | 23% |
| 6 hours | Not copycat | 5441 | -42% | -66% | 17% |
| 24 hours | Copycat | 2746 | -31% | -69% | 12% |
| 24 hours | Not copycat | 4977 | +578% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3530 | -18% | -32% | +468% | -67% | -45% | -85% |
| skip: only … top traders still holding | 2876 | -42% | -64% | -51% | -80% | -52% | -86% |
| skip: top traders already selling | 2633 | -25% | -41% | -43% | -69% | +1376% | -82% |
| skip: coin is … min old | 1624 | -4% | -9% | -16% | -26% | -27% | -53% |
| skip: market cap $… outside range | 849 | -4% | -1% | -10% | -6% | -12% | -18% |
| skip: liquidity only $… | 493 | -33% | -100% | -52% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 374 | - | - | - | - | - | - |
| skip: top traders only bought $… | 332 | -21% | -6% | -22% | -9% | -30% | -32% |
| skip: already holding it | 68 | +14% | -31% | -48% | -71% | -3% | -88% |
| skip: already up …% since the alert | 20 | -12% | -44% | -75% | -84% | -90% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -57% | -68% | -71% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
