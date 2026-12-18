# Paper-trading scoreboard

Updated 2026-12-18 18:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $22.63 (-77.4%) = cash $19.64 + open coins $2.99 (started $100.00)
- Closed trades: 241 | wins 64 | open 1
- Profit: -$78.36 | average win +$3.98 | average loss -$1.88
- Profit without the single best trade: -$91.00
- How trades ended: stop loss 175, take profit 62, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| OFF | 12-18 17:10 | $2.00 | +50% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 21:50 | eepy | -$0.90 | stop loss (-44%) |
| 12-17 21:35 | MOUSE | -$0.86 | stop loss (-42%) |
| 12-17 22:25 | EARTH | -$1.06 | stop loss (-52%) |
| 12-17 23:50 | Worgl | +$2.49 | take profit (+129%) |
| 12-18 01:15 | edge | +$2.26 | take profit (+117%) |
| 12-18 02:00 | COGENT | -$1.40 | stop loss (-69%) |
| 12-18 03:30 | SINGULARITY | +$2.02 | take profit (+105%) |
| 12-18 05:30 | Zerocoin | -$1.15 | stop loss (-57%) |
| 12-18 06:35 | ANIME | -$0.98 | stop loss (-48%) |
| 12-18 15:50 | Milla | -$0.82 | stop loss (-40%) |

**Alert scorecard** (12977 FOMO alerts logged, 242 bought; 4893 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11717 | -21% | -28% | 25% | +8% | -22% |
| 6 hours | 11618 | -35% | -54% | 19% | -30% | -35% |
| 24 hours | 11126 | +242% | -72% | 14% | -30% | +247% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4521 | -13% | -18% | 28% |
| 1 hour | Not trending | 7187 | -27% | -39% | 24% |
| 1 hour | Graduated | 9100 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2613 | -59% | -100% | 10% |
| 6 hours | Trending | 4494 | -29% | -42% | 20% |
| 6 hours | Not trending | 7115 | -39% | -62% | 18% |
| 6 hours | Graduated | 9025 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2589 | -66% | -100% | 7% |
| 24 hours | Trending | 4319 | -32% | -65% | 15% |
| 24 hours | Not trending | 6798 | +416% | -78% | 13% |
| 24 hours | Graduated | 8640 | -30% | -61% | 16% |
| 24 hours | Still bonding | 2482 | +1189% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4070 | -10% | -17% | 30% |
| 1 hour | Not copycat | 7647 | -27% | -37% | 23% |
| 6 hours | Copycat | 4051 | -24% | -41% | 22% |
| 6 hours | Not copycat | 7567 | -41% | -63% | 18% |
| 24 hours | Copycat | 3909 | -34% | -67% | 12% |
| 24 hours | Not copycat | 7217 | +391% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4893 | -19% | -30% | +329% | -62% | -44% | -79% |
| skip: only … top traders still holding | 3826 | -41% | -65% | -52% | -80% | -54% | -87% |
| skip: top traders already selling | 3620 | -18% | -40% | -37% | -67% | +929% | -82% |
| skip: coin is … min old | 2286 | -5% | -9% | -15% | -24% | -27% | -51% |
| skip: market cap $… outside range | 1232 | -5% | -2% | -11% | -8% | -16% | -23% |
| skip: liquidity only $… | 666 | -37% | -100% | -55% | -100% | -21% | -100% |
| skip: no DEX Screener price yet | 524 | - | - | - | - | - | - |
| skip: top traders only bought $… | 429 | -18% | -6% | -21% | -12% | -30% | -36% |
| skip: already holding it | 92 | +5% | -27% | -43% | -60% | -20% | -87% |
| skip: already up …% since the alert | 25 | -12% | -37% | -70% | -76% | -84% | -92% |
| skip: bought it recently | 24 | -6% | -37% | -55% | -66% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
