# Paper-trading scoreboard

Updated 2026-12-19 20:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $12.63 (-87.4%) = cash $11.39 + open coins $1.24 (started $100.00)
- Closed trades: 259 | wins 67 | open 1
- Profit: -$86.61 | average win +$3.95 | average loss -$1.83
- Profit without the single best trade: -$99.25
- How trades ended: stop loss 190, take profit 65, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Quinn | 12-19 19:40 | $2.00 | -38% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-19 07:25 | TOGI | +$3.75 | take profit (+193%) |
| 12-19 08:35 | Horse | -$1.17 | stop loss (-58%) |
| 12-19 09:05 | coal | -$1.83 | stop loss (-91%) |
| 12-19 09:50 | ADINROSS | -$1.04 | stop loss (-51%) |
| 12-19 13:50 | PIKACHU | -$0.89 | stop loss (-43%) |
| 12-19 13:35 | RATTLESVM | -$0.85 | stop loss (-42%) |
| 12-19 13:55 | AwesomeFreeAi | -$1.61 | stop loss (-80%) |
| 12-19 15:10 | COMPUTE | -$1.04 | stop loss (-51%) |
| 12-19 19:25 | INSTAR | +$2.98 | take profit (+154%) |
| 12-19 19:05 | WEWO | -$0.85 | stop loss (-41%) |

**Alert scorecard** (13665 FOMO alerts logged, 260 bought; 5305 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12310 | -21% | -28% | 25% | +9% | -22% |
| 6 hours | 12161 | -35% | -54% | 19% | -26% | -35% |
| 24 hours | 11779 | +227% | -73% | 14% | -25% | +232% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4754 | -12% | -18% | 29% |
| 1 hour | Not trending | 7547 | -27% | -39% | 23% |
| 1 hour | Graduated | 9549 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2757 | -59% | -100% | 10% |
| 6 hours | Trending | 4689 | -29% | -42% | 20% |
| 6 hours | Not trending | 7463 | -39% | -63% | 18% |
| 6 hours | Graduated | 9436 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2721 | -66% | -100% | 7% |
| 24 hours | Trending | 4544 | -31% | -65% | 16% |
| 24 hours | Not trending | 7226 | +389% | -78% | 13% |
| 24 hours | Graduated | 9145 | -30% | -61% | 16% |
| 24 hours | Still bonding | 2630 | +1118% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4240 | -10% | -17% | 30% |
| 1 hour | Not copycat | 8070 | -27% | -37% | 23% |
| 6 hours | Copycat | 4201 | -24% | -41% | 22% |
| 6 hours | Not copycat | 7960 | -41% | -64% | 17% |
| 24 hours | Copycat | 4080 | -33% | -67% | 12% |
| 24 hours | Not copycat | 7699 | +364% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5305 | -18% | -29% | +304% | -60% | -44% | -79% |
| skip: only … top traders still holding | 4062 | -41% | -64% | -52% | -79% | -54% | -87% |
| skip: top traders already selling | 3820 | -18% | -39% | -37% | -67% | +880% | -82% |
| skip: coin is … min old | 2404 | -4% | -9% | -15% | -24% | -26% | -49% |
| skip: market cap $… outside range | 1244 | -5% | -2% | -11% | -8% | -15% | -22% |
| skip: liquidity only $… | 724 | -39% | -100% | -54% | -100% | -22% | -100% |
| skip: no DEX Screener price yet | 540 | - | - | - | - | - | - |
| skip: top traders only bought $… | 449 | -17% | -6% | -22% | -12% | -28% | -37% |
| skip: already holding it | 100 | +8% | -27% | -42% | -65% | -20% | -87% |
| skip: already up …% since the alert | 26 | -15% | -37% | -69% | -76% | -83% | -91% |
| skip: bought it recently | 25 | -1% | -34% | -45% | -63% | -66% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
