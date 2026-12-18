# Paper-trading scoreboard

Updated 2026-12-18 15:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $22.18 (-77.8%) = cash $20.46 + open coins $1.72 (started $100.00)
- Closed trades: 240 | wins 64 | open 1
- Profit: -$77.54 | average win +$3.98 | average loss -$1.89
- Profit without the single best trade: -$90.18
- How trades ended: stop loss 174, take profit 62, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Milla | 12-18 14:45 | $2.00 | -14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 19:05 | pixel | -$0.95 | stop loss (-47%) |
| 12-17 21:50 | eepy | -$0.90 | stop loss (-44%) |
| 12-17 21:35 | MOUSE | -$0.86 | stop loss (-42%) |
| 12-17 22:25 | EARTH | -$1.06 | stop loss (-52%) |
| 12-17 23:50 | Worgl | +$2.49 | take profit (+129%) |
| 12-18 01:15 | edge | +$2.26 | take profit (+117%) |
| 12-18 02:00 | COGENT | -$1.40 | stop loss (-69%) |
| 12-18 03:30 | SINGULARITY | +$2.02 | take profit (+105%) |
| 12-18 05:30 | Zerocoin | -$1.15 | stop loss (-57%) |
| 12-18 06:35 | ANIME | -$0.98 | stop loss (-48%) |

**Alert scorecard** (12917 FOMO alerts logged, 241 bought; 4843 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11657 | -21% | -28% | 25% | +8% | -22% |
| 6 hours | 11544 | -35% | -54% | 19% | -30% | -35% |
| 24 hours | 11047 | +244% | -72% | 14% | -30% | +250% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4509 | -13% | -18% | 28% |
| 1 hour | Not trending | 7139 | -27% | -39% | 24% |
| 1 hour | Graduated | 9054 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2599 | -59% | -100% | 10% |
| 6 hours | Trending | 4459 | -29% | -43% | 20% |
| 6 hours | Not trending | 7076 | -39% | -63% | 18% |
| 6 hours | Graduated | 8965 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2575 | -66% | -100% | 7% |
| 24 hours | Trending | 4295 | -32% | -65% | 15% |
| 24 hours | Not trending | 6743 | +420% | -78% | 13% |
| 24 hours | Graduated | 8588 | -30% | -62% | 16% |
| 24 hours | Still bonding | 2455 | +1203% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4063 | -10% | -17% | 30% |
| 1 hour | Not copycat | 7594 | -27% | -37% | 23% |
| 6 hours | Copycat | 4029 | -24% | -41% | 22% |
| 6 hours | Not copycat | 7515 | -41% | -63% | 17% |
| 24 hours | Copycat | 3897 | -34% | -67% | 12% |
| 24 hours | Not copycat | 7150 | +395% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4843 | -18% | -30% | +331% | -62% | -44% | -79% |
| skip: only … top traders still holding | 3793 | -41% | -65% | -53% | -80% | -54% | -87% |
| skip: top traders already selling | 3613 | -18% | -40% | -37% | -67% | +933% | -82% |
| skip: coin is … min old | 2277 | -5% | -9% | -16% | -24% | -27% | -51% |
| skip: market cap $… outside range | 1231 | -5% | -2% | -11% | -8% | -16% | -23% |
| skip: liquidity only $… | 662 | -37% | -100% | -56% | -100% | -20% | -100% |
| skip: no DEX Screener price yet | 521 | - | - | - | - | - | - |
| skip: top traders only bought $… | 428 | -17% | -6% | -21% | -12% | -30% | -36% |
| skip: already holding it | 92 | +6% | -27% | -43% | -60% | -20% | -87% |
| skip: already up …% since the alert | 24 | -12% | -37% | -70% | -76% | -84% | -92% |
| skip: bought it recently | 24 | -6% | -37% | -55% | -66% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
