# Paper-trading scoreboard

Updated 2026-12-19 21:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $12.48 (-87.5%) = cash $8.30 + open coins $4.18 (started $100.00)
- Closed trades: 260 | wins 67 | open 2
- Profit: -$87.70 | average win +$3.95 | average loss -$1.82
- Profit without the single best trade: -$100.34
- How trades ended: stop loss 191, take profit 65, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Hammy | 12-19 21:05 | $2.00 | +11% |
| GROOM | 12-19 21:50 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-19 08:35 | Horse | -$1.17 | stop loss (-58%) |
| 12-19 09:05 | coal | -$1.83 | stop loss (-91%) |
| 12-19 09:50 | ADINROSS | -$1.04 | stop loss (-51%) |
| 12-19 13:50 | PIKACHU | -$0.89 | stop loss (-43%) |
| 12-19 13:35 | RATTLESVM | -$0.85 | stop loss (-42%) |
| 12-19 13:55 | AwesomeFreeAi | -$1.61 | stop loss (-80%) |
| 12-19 15:10 | COMPUTE | -$1.04 | stop loss (-51%) |
| 12-19 19:25 | INSTAR | +$2.98 | take profit (+154%) |
| 12-19 19:05 | WEWO | -$0.85 | stop loss (-41%) |
| 12-19 20:20 | Quinn | -$1.09 | stop loss (-54%) |

**Alert scorecard** (13742 FOMO alerts logged, 262 bought; 5346 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12395 | -21% | -28% | 26% | +9% | -22% |
| 6 hours | 12198 | -35% | -54% | 19% | -26% | -35% |
| 24 hours | 11830 | +226% | -72% | 14% | -18% | +231% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4804 | -11% | -18% | 29% |
| 1 hour | Not trending | 7582 | -27% | -39% | 23% |
| 1 hour | Graduated | 9626 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2765 | -60% | -100% | 10% |
| 6 hours | Trending | 4699 | -29% | -42% | 20% |
| 6 hours | Not trending | 7490 | -39% | -63% | 18% |
| 6 hours | Graduated | 9461 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2733 | -66% | -100% | 7% |
| 24 hours | Trending | 4564 | -31% | -65% | 16% |
| 24 hours | Not trending | 7257 | +387% | -78% | 13% |
| 24 hours | Graduated | 9186 | -29% | -61% | 16% |
| 24 hours | Still bonding | 2640 | +1114% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4259 | -10% | -17% | 30% |
| 1 hour | Not copycat | 8136 | -27% | -37% | 23% |
| 6 hours | Copycat | 4215 | -24% | -41% | 22% |
| 6 hours | Not copycat | 7983 | -41% | -64% | 17% |
| 24 hours | Copycat | 4093 | -33% | -67% | 12% |
| 24 hours | Not copycat | 7737 | +363% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5346 | -18% | -29% | +301% | -61% | -44% | -79% |
| skip: only … top traders still holding | 4086 | -41% | -63% | -52% | -79% | -54% | -87% |
| skip: top traders already selling | 3837 | -17% | -39% | -37% | -67% | +876% | -82% |
| skip: coin is … min old | 2424 | -4% | -9% | -15% | -24% | -26% | -48% |
| skip: market cap $… outside range | 1245 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 731 | -38% | -100% | -55% | -100% | -22% | -100% |
| skip: no DEX Screener price yet | 541 | - | - | - | - | - | - |
| skip: top traders only bought $… | 450 | -17% | -6% | -22% | -12% | -28% | -38% |
| skip: already holding it | 104 | +7% | -29% | -42% | -65% | -20% | -87% |
| skip: already up …% since the alert | 26 | -15% | -37% | -69% | -76% | -83% | -91% |
| skip: bought it recently | 25 | -1% | -34% | -45% | -63% | -44% | -82% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
