# Paper-trading scoreboard

Updated 2026-12-18 03:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $23.61 (-76.4%) = cash $20.57 + open coins $3.04 (started $100.00)
- Closed trades: 237 | wins 63 | open 1
- Profit: -$77.43 | average win +$4.01 | average loss -$1.90
- Profit without the single best trade: -$90.07
- How trades ended: stop loss 172, take profit 61, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SINGULARITY | 12-18 03:20 | $2.00 | +53% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 07:05 | TOYS | -$0.87 | stop loss (-43%) |
| 12-17 14:50 | right | -$1.00 | stop loss (-49%) |
| 12-17 18:25 | SATOSHI | -$0.95 | stop loss (-46%) |
| 12-17 19:05 | pixel | -$0.95 | stop loss (-47%) |
| 12-17 21:50 | eepy | -$0.90 | stop loss (-44%) |
| 12-17 21:35 | MOUSE | -$0.86 | stop loss (-42%) |
| 12-17 22:25 | EARTH | -$1.06 | stop loss (-52%) |
| 12-17 23:50 | Worgl | +$2.49 | take profit (+129%) |
| 12-18 01:15 | edge | +$2.26 | take profit (+117%) |
| 12-18 02:00 | COGENT | -$1.40 | stop loss (-69%) |

**Alert scorecard** (12637 FOMO alerts logged, 238 bought; 4700 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11384 | -21% | -28% | 25% | +9% | -22% |
| 6 hours | 11211 | -35% | -54% | 19% | -29% | -35% |
| 24 hours | 10777 | +251% | -72% | 14% | -29% | +257% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4400 | -13% | -18% | 28% |
| 1 hour | Not trending | 6975 | -27% | -39% | 24% |
| 1 hour | Graduated | 8844 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2536 | -59% | -100% | 10% |
| 6 hours | Trending | 4337 | -30% | -43% | 20% |
| 6 hours | Not trending | 6865 | -39% | -63% | 18% |
| 6 hours | Graduated | 8696 | -27% | -39% | 22% |
| 6 hours | Still bonding | 2511 | -66% | -100% | 7% |
| 24 hours | Trending | 4221 | -32% | -65% | 15% |
| 24 hours | Not trending | 6547 | +434% | -77% | 13% |
| 24 hours | Graduated | 8426 | -30% | -62% | 16% |
| 24 hours | Still bonding | 2347 | +1262% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3992 | -9% | -16% | 30% |
| 1 hour | Not copycat | 7392 | -28% | -38% | 23% |
| 6 hours | Copycat | 3924 | -24% | -40% | 22% |
| 6 hours | Not copycat | 7287 | -41% | -64% | 17% |
| 24 hours | Copycat | 3831 | -34% | -67% | 12% |
| 24 hours | Not copycat | 6946 | +408% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4700 | -18% | -30% | +351% | -61% | -43% | -79% |
| skip: only … top traders still holding | 3705 | -42% | -65% | -53% | -80% | -53% | -86% |
| skip: top traders already selling | 3548 | -19% | -40% | -37% | -67% | +959% | -81% |
| skip: coin is … min old | 2200 | -5% | -9% | -16% | -25% | -28% | -51% |
| skip: market cap $… outside range | 1218 | -5% | -2% | -11% | -8% | -16% | -23% |
| skip: liquidity only $… | 649 | -37% | -100% | -56% | -100% | -19% | -100% |
| skip: no DEX Screener price yet | 514 | - | - | - | - | - | - |
| skip: top traders only bought $… | 417 | -17% | -5% | -21% | -12% | -30% | -35% |
| skip: already holding it | 91 | +6% | -27% | -43% | -63% | -20% | -87% |
| skip: already up …% since the alert | 24 | -12% | -37% | -70% | -76% | -87% | -92% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
