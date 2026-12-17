# Paper-trading scoreboard

Updated 2026-12-17 22:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $20.25 (-79.7%) = cash $18.28 + open coins $1.97 (started $100.00)
- Closed trades: 233 | wins 61 | open 1
- Profit: -$79.72 | average win +$4.07 | average loss -$1.91
- Profit without the single best trade: -$92.36
- How trades ended: stop loss 170, take profit 59, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| EARTH | 12-17 22:15 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 00:55 | 2ihr4q1G | -$1.87 | stop loss (-93%) |
| 12-17 01:45 | PQC | -$0.97 | stop loss (-48%) |
| 12-17 02:10 | Pablito | +$2.60 | take profit (+134%) |
| 12-17 02:30 | MMGA | -$1.77 | stop loss (-88%) |
| 12-17 07:05 | TOYS | -$0.87 | stop loss (-43%) |
| 12-17 14:50 | right | -$1.00 | stop loss (-49%) |
| 12-17 18:25 | SATOSHI | -$0.95 | stop loss (-46%) |
| 12-17 19:05 | pixel | -$0.95 | stop loss (-47%) |
| 12-17 21:50 | eepy | -$0.90 | stop loss (-44%) |
| 12-17 21:35 | MOUSE | -$0.86 | stop loss (-42%) |

**Alert scorecard** (12450 FOMO alerts logged, 234 bought; 4586 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11207 | -21% | -28% | 25% | +9% | -22% |
| 6 hours | 11067 | -35% | -54% | 19% | -28% | -35% |
| 24 hours | 10523 | +257% | -72% | 14% | -28% | +263% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4336 | -13% | -18% | 28% |
| 1 hour | Not trending | 6862 | -27% | -39% | 24% |
| 1 hour | Graduated | 8692 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2511 | -58% | -100% | 10% |
| 6 hours | Trending | 4300 | -30% | -43% | 20% |
| 6 hours | Not trending | 6758 | -39% | -63% | 18% |
| 6 hours | Graduated | 8601 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2462 | -66% | -100% | 7% |
| 24 hours | Trending | 4115 | -33% | -65% | 15% |
| 24 hours | Not trending | 6399 | +443% | -77% | 13% |
| 24 hours | Graduated | 8218 | -31% | -62% | 16% |
| 24 hours | Still bonding | 2301 | +1285% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3924 | -9% | -16% | 30% |
| 1 hour | Not copycat | 7283 | -28% | -38% | 23% |
| 6 hours | Copycat | 3898 | -24% | -40% | 22% |
| 6 hours | Not copycat | 7169 | -41% | -64% | 17% |
| 24 hours | Copycat | 3775 | -33% | -67% | 12% |
| 24 hours | Not copycat | 6748 | +419% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4586 | -18% | -30% | +356% | -61% | -43% | -80% |
| skip: only … top traders still holding | 3662 | -41% | -65% | -53% | -80% | -53% | -86% |
| skip: top traders already selling | 3490 | -18% | -40% | -36% | -67% | +987% | -82% |
| skip: coin is … min old | 2143 | -5% | -9% | -16% | -25% | -27% | -51% |
| skip: market cap $… outside range | 1211 | -5% | -2% | -11% | -8% | -16% | -23% |
| skip: liquidity only $… | 645 | -36% | -100% | -55% | -100% | -39% | -100% |
| skip: no DEX Screener price yet | 508 | - | - | - | - | - | - |
| skip: top traders only bought $… | 410 | -17% | -5% | -21% | -12% | -30% | -35% |
| skip: already holding it | 90 | +5% | -27% | -44% | -65% | -20% | -87% |
| skip: already up …% since the alert | 24 | -12% | -37% | -70% | -76% | -87% | -92% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
