# Paper-trading scoreboard

Updated 2026-12-20 01:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $6.36 (-93.6%) = cash $4.39 + open coins $1.97 (started $100.00)
- Closed trades: 265 | wins 67 | open 1
- Profit: -$93.61 | average win +$3.95 | average loss -$1.81
- Profit without the single best trade: -$106.25
- How trades ended: stop loss 196, take profit 65, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| clavcoin | 12-20 01:05 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-19 13:55 | AwesomeFreeAi | -$1.61 | stop loss (-80%) |
| 12-19 15:10 | COMPUTE | -$1.04 | stop loss (-51%) |
| 12-19 19:25 | INSTAR | +$2.98 | take profit (+154%) |
| 12-19 19:05 | WEWO | -$0.85 | stop loss (-41%) |
| 12-19 20:20 | Quinn | -$1.09 | stop loss (-54%) |
| 12-19 22:10 | Hammy | -$0.93 | stop loss (-45%) |
| 12-19 22:20 | GROOM | -$0.97 | stop loss (-48%) |
| 12-19 22:35 | COAL | -$1.12 | stop loss (-55%) |
| 12-20 00:50 | ataky | -$1.56 | stop loss (-78%) |
| 12-20 01:05 | Jade | -$1.33 | stop loss (-66%) |

**Alert scorecard** (13851 FOMO alerts logged, 266 bought; 5412 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12506 | -21% | -28% | 25% | +8% | -22% |
| 6 hours | 12315 | -35% | -54% | 19% | -21% | -35% |
| 24 hours | 11913 | +224% | -72% | 14% | -18% | +229% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4842 | -12% | -18% | 29% |
| 1 hour | Not trending | 7655 | -27% | -39% | 23% |
| 1 hour | Graduated | 9710 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2792 | -60% | -100% | 10% |
| 6 hours | Trending | 4757 | -28% | -42% | 20% |
| 6 hours | Not trending | 7549 | -39% | -63% | 18% |
| 6 hours | Graduated | 9554 | -25% | -39% | 22% |
| 6 hours | Still bonding | 2757 | -66% | -100% | 7% |
| 24 hours | Trending | 4608 | -31% | -65% | 16% |
| 24 hours | Not trending | 7296 | +385% | -78% | 13% |
| 24 hours | Graduated | 9254 | -29% | -61% | 16% |
| 24 hours | Still bonding | 2655 | +1107% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4288 | -10% | -17% | 30% |
| 1 hour | Not copycat | 8218 | -27% | -37% | 23% |
| 6 hours | Copycat | 4241 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8074 | -40% | -63% | 17% |
| 24 hours | Copycat | 4119 | -33% | -67% | 12% |
| 24 hours | Not copycat | 7794 | +360% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5412 | -18% | -29% | +297% | -60% | -44% | -79% |
| skip: only … top traders still holding | 4113 | -41% | -63% | -52% | -79% | -54% | -87% |
| skip: top traders already selling | 3853 | -17% | -39% | -36% | -67% | +868% | -82% |
| skip: coin is … min old | 2458 | -4% | -9% | -15% | -24% | -26% | -49% |
| skip: market cap $… outside range | 1247 | -5% | -2% | -11% | -8% | -15% | -22% |
| skip: liquidity only $… | 741 | -39% | -100% | -54% | -100% | -23% | -100% |
| skip: no DEX Screener price yet | 552 | - | - | - | - | - | - |
| skip: top traders only bought $… | 453 | -18% | -6% | -22% | -12% | -28% | -37% |
| skip: already holding it | 105 | +4% | -32% | -19% | -60% | -20% | -87% |
| skip: already up …% since the alert | 27 | -18% | -38% | -69% | -76% | -84% | -92% |
| skip: bought it recently | 25 | -1% | -34% | -45% | -63% | -44% | -82% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
