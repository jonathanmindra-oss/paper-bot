# Paper-trading scoreboard

Updated 2026-12-19 19:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $12.53 (-87.5%) = cash $7.26 + open coins $5.27 (started $100.00)
- Closed trades: 257 | wins 66 | open 2
- Profit: -$88.74 | average win +$3.96 | average loss -$1.83
- Profit without the single best trade: -$101.38
- How trades ended: stop loss 189, take profit 64, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| INSTAR | 12-19 18:50 | $2.00 | +66% |
| WEWO | 12-19 19:00 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-19 01:50 | RATTLE | -$1.83 | stop loss (-91%) |
| 12-19 05:55 | SANTA | -$1.02 | stop loss (-50%) |
| 12-19 07:25 | TOGI | +$3.75 | take profit (+193%) |
| 12-19 08:35 | Horse | -$1.17 | stop loss (-58%) |
| 12-19 09:05 | coal | -$1.83 | stop loss (-91%) |
| 12-19 09:50 | ADINROSS | -$1.04 | stop loss (-51%) |
| 12-19 13:50 | PIKACHU | -$0.89 | stop loss (-43%) |
| 12-19 13:35 | RATTLESVM | -$0.85 | stop loss (-42%) |
| 12-19 13:55 | AwesomeFreeAi | -$1.61 | stop loss (-80%) |
| 12-19 15:10 | COMPUTE | -$1.04 | stop loss (-51%) |

**Alert scorecard** (13605 FOMO alerts logged, 259 bought; 5291 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12250 | -22% | -28% | 25% | +7% | -22% |
| 6 hours | 12140 | -35% | -54% | 19% | -25% | -35% |
| 24 hours | 11746 | +227% | -72% | 14% | -24% | +233% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4731 | -13% | -18% | 28% |
| 1 hour | Not trending | 7510 | -27% | -39% | 23% |
| 1 hour | Graduated | 9499 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2747 | -59% | -100% | 10% |
| 6 hours | Trending | 4681 | -29% | -42% | 20% |
| 6 hours | Not trending | 7450 | -39% | -63% | 18% |
| 6 hours | Graduated | 9416 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2720 | -66% | -100% | 7% |
| 24 hours | Trending | 4529 | -31% | -65% | 16% |
| 24 hours | Not trending | 7208 | +390% | -78% | 13% |
| 24 hours | Graduated | 9120 | -30% | -61% | 16% |
| 24 hours | Still bonding | 2622 | +1122% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4224 | -10% | -17% | 30% |
| 1 hour | Not copycat | 8026 | -28% | -37% | 23% |
| 6 hours | Copycat | 4194 | -24% | -41% | 22% |
| 6 hours | Not copycat | 7946 | -41% | -64% | 17% |
| 24 hours | Copycat | 4078 | -33% | -67% | 12% |
| 24 hours | Not copycat | 7668 | +366% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5291 | -18% | -29% | +304% | -60% | -44% | -80% |
| skip: only … top traders still holding | 4046 | -41% | -64% | -52% | -79% | -54% | -87% |
| skip: top traders already selling | 3794 | -18% | -40% | -37% | -67% | +884% | -82% |
| skip: coin is … min old | 2392 | -5% | -9% | -15% | -24% | -26% | -49% |
| skip: market cap $… outside range | 1244 | -5% | -2% | -11% | -8% | -15% | -22% |
| skip: liquidity only $… | 723 | -38% | -100% | -54% | -100% | -21% | -100% |
| skip: no DEX Screener price yet | 539 | - | - | - | - | - | - |
| skip: top traders only bought $… | 447 | -17% | -6% | -22% | -12% | -28% | -37% |
| skip: already holding it | 99 | +2% | -31% | -41% | -63% | -20% | -87% |
| skip: already up …% since the alert | 26 | -15% | -37% | -69% | -76% | -83% | -91% |
| skip: bought it recently | 25 | -1% | -34% | -45% | -63% | -66% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
