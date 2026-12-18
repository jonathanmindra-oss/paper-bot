# Paper-trading scoreboard

Updated 2026-12-18 05:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $23.83 (-76.2%) = cash $22.59 + open coins $1.24 (started $100.00)
- Closed trades: 238 | wins 64 | open 1
- Profit: -$75.41 | average win +$3.98 | average loss -$1.90
- Profit without the single best trade: -$88.05
- How trades ended: stop loss 172, take profit 62, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Zerocoin | 12-18 05:00 | $2.00 | -37% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 14:50 | right | -$1.00 | stop loss (-49%) |
| 12-17 18:25 | SATOSHI | -$0.95 | stop loss (-46%) |
| 12-17 19:05 | pixel | -$0.95 | stop loss (-47%) |
| 12-17 21:50 | eepy | -$0.90 | stop loss (-44%) |
| 12-17 21:35 | MOUSE | -$0.86 | stop loss (-42%) |
| 12-17 22:25 | EARTH | -$1.06 | stop loss (-52%) |
| 12-17 23:50 | Worgl | +$2.49 | take profit (+129%) |
| 12-18 01:15 | edge | +$2.26 | take profit (+117%) |
| 12-18 02:00 | COGENT | -$1.40 | stop loss (-69%) |
| 12-18 03:30 | SINGULARITY | +$2.02 | take profit (+105%) |

**Alert scorecard** (12693 FOMO alerts logged, 239 bought; 4720 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11442 | -21% | -28% | 25% | +9% | -22% |
| 6 hours | 11278 | -35% | -54% | 19% | -29% | -35% |
| 24 hours | 10851 | +249% | -72% | 14% | -29% | +255% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4424 | -13% | -18% | 28% |
| 1 hour | Not trending | 7009 | -27% | -39% | 24% |
| 1 hour | Graduated | 8896 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2542 | -59% | -100% | 10% |
| 6 hours | Trending | 4360 | -30% | -42% | 20% |
| 6 hours | Not trending | 6909 | -39% | -63% | 18% |
| 6 hours | Graduated | 8752 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2522 | -66% | -100% | 7% |
| 24 hours | Trending | 4242 | -32% | -66% | 15% |
| 24 hours | Not trending | 6600 | +430% | -77% | 13% |
| 24 hours | Graduated | 8469 | -30% | -62% | 16% |
| 24 hours | Still bonding | 2378 | +1244% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4004 | -9% | -16% | 30% |
| 1 hour | Not copycat | 7438 | -28% | -38% | 23% |
| 6 hours | Copycat | 3954 | -24% | -40% | 22% |
| 6 hours | Not copycat | 7324 | -41% | -64% | 17% |
| 24 hours | Copycat | 3867 | -34% | -67% | 12% |
| 24 hours | Not copycat | 6984 | +406% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4720 | -18% | -30% | +345% | -62% | -43% | -79% |
| skip: only … top traders still holding | 3721 | -42% | -65% | -53% | -80% | -54% | -86% |
| skip: top traders already selling | 3559 | -19% | -40% | -37% | -67% | +948% | -81% |
| skip: coin is … min old | 2219 | -5% | -9% | -16% | -25% | -28% | -51% |
| skip: market cap $… outside range | 1219 | -5% | -2% | -11% | -8% | -16% | -23% |
| skip: liquidity only $… | 653 | -37% | -100% | -56% | -100% | -19% | -100% |
| skip: no DEX Screener price yet | 515 | - | - | - | - | - | - |
| skip: top traders only bought $… | 418 | -17% | -6% | -21% | -12% | -30% | -35% |
| skip: already holding it | 91 | +6% | -27% | -43% | -63% | -20% | -87% |
| skip: already up …% since the alert | 24 | -12% | -37% | -70% | -76% | -87% | -92% |
| skip: bought it recently | 24 | -6% | -37% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
