# Paper-trading scoreboard

Updated 2026-12-20 07:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $3.53 (-96.5%) = cash $1.56 + open coins $1.97 (started $100.00)
- Closed trades: 270 | wins 68 | open 1
- Profit: -$96.44 | average win +$3.92 | average loss -$1.80
- Profit without the single best trade: -$109.08
- How trades ended: stop loss 200, take profit 66, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| RENTR | 12-20 07:35 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-19 22:10 | Hammy | -$0.93 | stop loss (-45%) |
| 12-19 22:20 | GROOM | -$0.97 | stop loss (-48%) |
| 12-19 22:35 | COAL | -$1.12 | stop loss (-55%) |
| 12-20 00:50 | ataky | -$1.56 | stop loss (-78%) |
| 12-20 01:05 | Jade | -$1.33 | stop loss (-66%) |
| 12-20 01:10 | clavcoin | -$1.94 | stop loss (-97%) |
| 12-20 01:55 | Imagine | -$1.23 | stop loss (-61%) |
| 12-20 02:20 | DECLAUDE | -$0.93 | stop loss (-45%) |
| 12-20 02:30 | NIKUMARU | +$2.14 | take profit (+111%) |
| 12-20 05:00 | TPB | -$0.87 | stop loss (-42%) |

**Alert scorecard** (14113 FOMO alerts logged, 271 bought; 5480 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12752 | -21% | -28% | 25% | +6% | -22% |
| 6 hours | 12551 | -34% | -54% | 19% | -22% | -34% |
| 24 hours | 12050 | +221% | -72% | 14% | -17% | +226% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4933 | -12% | -18% | 29% |
| 1 hour | Not trending | 7810 | -28% | -39% | 23% |
| 1 hour | Graduated | 9900 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2848 | -60% | -100% | 10% |
| 6 hours | Trending | 4858 | -27% | -42% | 21% |
| 6 hours | Not trending | 7684 | -39% | -63% | 18% |
| 6 hours | Graduated | 9744 | -25% | -39% | 23% |
| 6 hours | Still bonding | 2803 | -67% | -100% | 7% |
| 24 hours | Trending | 4649 | -30% | -65% | 16% |
| 24 hours | Not trending | 7392 | +380% | -78% | 13% |
| 24 hours | Graduated | 9357 | -29% | -61% | 17% |
| 24 hours | Still bonding | 2689 | +1092% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4341 | -11% | -17% | 30% |
| 1 hour | Not copycat | 8411 | -27% | -37% | 23% |
| 6 hours | Copycat | 4297 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8254 | -40% | -63% | 18% |
| 24 hours | Copycat | 4183 | -32% | -67% | 12% |
| 24 hours | Not copycat | 7867 | +356% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5480 | -18% | -28% | +289% | -59% | -44% | -79% |
| skip: only … top traders still holding | 4199 | -41% | -63% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 3909 | -18% | -39% | -35% | -67% | +862% | -82% |
| skip: coin is … min old | 2511 | -4% | -9% | -15% | -24% | -26% | -48% |
| skip: market cap $… outside range | 1267 | -5% | -2% | -11% | -8% | -15% | -22% |
| skip: liquidity only $… | 769 | -40% | -100% | -55% | -100% | -22% | -100% |
| skip: no DEX Screener price yet | 553 | - | - | - | - | - | - |
| skip: top traders only bought $… | 459 | -18% | -6% | -22% | -13% | -28% | -37% |
| skip: already holding it | 106 | +4% | -31% | -21% | -59% | -20% | -87% |
| skip: bought it recently | 28 | -6% | -42% | -45% | -63% | -44% | -82% |
| skip: already up …% since the alert | 27 | -18% | -38% | -70% | -77% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
