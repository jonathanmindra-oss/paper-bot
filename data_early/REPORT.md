# Paper-trading scoreboard

Updated 2026-12-16 13:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.81 (-60.2%) = cash $30.35 + open coins $9.46 (started $100.00)
- Closed trades: 209 | wins 58 | open 3
- Profit: -$61.12 | average win +$4.17 | average loss -$2.01
- Profit without the single best trade: -$73.76
- How trades ended: stop loss 150, take profit 57, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +25% |
| ODALL | 12-15 21:10 | $3.02 | +17% |
| AGENQ | 12-16 13:35 | $2.33 | -14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-15 21:55 | JokeBear | -$1.31 | stop loss (-42%) |
| 12-15 23:05 | Pigger | -$1.42 | stop loss (-47%) |
| 12-16 01:10 | OMNI | -$1.50 | stop loss (-52%) |
| 12-16 01:15 | ANIMAKER | -$1.58 | stop loss (-55%) |
| 12-16 02:25 | MIMI | -$2.45 | stop loss (-92%) |
| 12-16 04:30 | WET | -$1.53 | stop loss (-60%) |
| 12-16 07:05 | Miipʉvʉchi | +$2.38 | take profit (+102%) |
| 12-16 07:25 | YAPP | -$1.18 | stop loss (-45%) |
| 12-16 13:00 | TITS | -$1.50 | stop loss (-59%) |
| 12-16 12:45 | SALARY | -$1.30 | stop loss (-51%) |

**Alert scorecard** (11197 FOMO alerts logged, 212 bought; 4059 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 10001 | -21% | -28% | 25% | +15% | -22% |
| 6 hours | 9819 | -35% | -55% | 19% | -25% | -35% |
| 24 hours | 9032 | +304% | -74% | 14% | -30% | +311% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3921 | -11% | -18% | 29% |
| 1 hour | Not trending | 6071 | -27% | -40% | 23% |
| 1 hour | Graduated | 7759 | -9% | -16% | 30% |
| 1 hour | Still bonding | 2238 | -60% | -100% | 10% |
| 6 hours | Trending | 3876 | -29% | -43% | 20% |
| 6 hours | Not trending | 5934 | -39% | -63% | 18% |
| 6 hours | Graduated | 7610 | -26% | -40% | 22% |
| 6 hours | Still bonding | 2205 | -66% | -100% | 7% |
| 24 hours | Trending | 3533 | -36% | -66% | 15% |
| 24 hours | Not trending | 5490 | +523% | -79% | 13% |
| 24 hours | Graduated | 6934 | -33% | -62% | 16% |
| 24 hours | Still bonding | 2094 | +1419% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3591 | -7% | -15% | 31% |
| 1 hour | Not copycat | 6410 | -28% | -39% | 23% |
| 6 hours | Copycat | 3513 | -22% | -39% | 23% |
| 6 hours | Not copycat | 6306 | -42% | -65% | 17% |
| 24 hours | Copycat | 3138 | -33% | -69% | 12% |
| 24 hours | Not copycat | 5894 | +483% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4059 | -18% | -32% | +402% | -65% | -45% | -83% |
| skip: only … top traders still holding | 3303 | -42% | -64% | -53% | -80% | -54% | -87% |
| skip: top traders already selling | 3144 | -16% | -40% | -35% | -68% | +1159% | -82% |
| skip: coin is … min old | 1890 | -4% | -9% | -16% | -26% | -27% | -52% |
| skip: market cap $… outside range | 1094 | -5% | -2% | -9% | -7% | -10% | -16% |
| skip: liquidity only $… | 561 | -35% | -100% | -54% | -100% | -52% | -100% |
| skip: no DEX Screener price yet | 486 | - | - | - | - | - | - |
| skip: top traders only bought $… | 371 | -22% | -6% | -24% | -11% | -32% | -34% |
| skip: already holding it | 80 | +10% | -25% | -44% | -67% | -15% | -88% |
| skip: already up …% since the alert | 23 | -11% | -37% | -73% | -79% | -88% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -72% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | - | - |

## Coinbase trend rules

- Not started yet.
