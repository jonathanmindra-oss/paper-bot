# Paper-trading scoreboard

Updated 2026-12-18 01:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $22.48 (-77.5%) = cash $19.71 + open coins $2.77 (started $100.00)
- Closed trades: 235 | wins 62 | open 1
- Profit: -$78.29 | average win +$4.04 | average loss -$1.90
- Profit without the single best trade: -$90.93
- How trades ended: stop loss 171, take profit 60, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| edge | 12-18 01:05 | $2.00 | +39% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 02:10 | Pablito | +$2.60 | take profit (+134%) |
| 12-17 02:30 | MMGA | -$1.77 | stop loss (-88%) |
| 12-17 07:05 | TOYS | -$0.87 | stop loss (-43%) |
| 12-17 14:50 | right | -$1.00 | stop loss (-49%) |
| 12-17 18:25 | SATOSHI | -$0.95 | stop loss (-46%) |
| 12-17 19:05 | pixel | -$0.95 | stop loss (-47%) |
| 12-17 21:50 | eepy | -$0.90 | stop loss (-44%) |
| 12-17 21:35 | MOUSE | -$0.86 | stop loss (-42%) |
| 12-17 22:25 | EARTH | -$1.06 | stop loss (-52%) |
| 12-17 23:50 | Worgl | +$2.49 | take profit (+129%) |

**Alert scorecard** (12551 FOMO alerts logged, 236 bought; 4671 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11299 | -21% | -28% | 25% | +10% | -22% |
| 6 hours | 11158 | -35% | -54% | 19% | -29% | -35% |
| 24 hours | 10661 | +254% | -72% | 14% | -29% | +260% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4370 | -13% | -18% | 28% |
| 1 hour | Not trending | 6920 | -27% | -39% | 23% |
| 1 hour | Graduated | 8769 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2526 | -59% | -100% | 10% |
| 6 hours | Trending | 4324 | -30% | -43% | 20% |
| 6 hours | Not trending | 6825 | -39% | -63% | 18% |
| 6 hours | Graduated | 8666 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2488 | -66% | -100% | 7% |
| 24 hours | Trending | 4170 | -32% | -66% | 15% |
| 24 hours | Not trending | 6482 | +439% | -77% | 13% |
| 24 hours | Graduated | 8328 | -30% | -62% | 16% |
| 24 hours | Still bonding | 2329 | +1272% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3956 | -9% | -16% | 30% |
| 1 hour | Not copycat | 7343 | -28% | -38% | 23% |
| 6 hours | Copycat | 3919 | -24% | -40% | 22% |
| 6 hours | Not copycat | 7239 | -41% | -64% | 17% |
| 24 hours | Copycat | 3811 | -33% | -67% | 12% |
| 24 hours | Not copycat | 6850 | +414% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4671 | -18% | -30% | +353% | -61% | -43% | -80% |
| skip: only … top traders still holding | 3678 | -42% | -65% | -53% | -80% | -53% | -86% |
| skip: top traders already selling | 3531 | -18% | -40% | -37% | -67% | +971% | -82% |
| skip: coin is … min old | 2170 | -5% | -9% | -16% | -25% | -28% | -51% |
| skip: market cap $… outside range | 1218 | -5% | -2% | -11% | -8% | -16% | -23% |
| skip: liquidity only $… | 645 | -36% | -100% | -56% | -100% | -20% | -100% |
| skip: no DEX Screener price yet | 512 | - | - | - | - | - | - |
| skip: top traders only bought $… | 413 | -17% | -5% | -21% | -11% | -30% | -35% |
| skip: already holding it | 91 | +6% | -27% | -44% | -65% | -21% | -88% |
| skip: already up …% since the alert | 24 | -12% | -37% | -70% | -76% | -87% | -92% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
