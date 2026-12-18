# Paper-trading scoreboard

Updated 2026-12-18 00:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $51.74 (-48.3%) = cash $51.74 + open coins $0.00 (started $100.00)
- Closed trades: 22 | wins 3 | open 0
- Profit: -$48.26 | average win +$11.40 | average loss -$4.34
- Profit without the single best trade: -$72.71
- How trades ended: stop loss 17, take profit 2, time limit 3

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |
| 12-17 17:30 | ISO | +$0.98 | time limit (+16%) |
| 12-17 21:15 | ODALL | -$1.60 | time limit (-21%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |

**Alert scorecard** (5170 FOMO alerts logged, 22 bought; 3015 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4690 | -15% | -14% | 30% | -35% | -15% |
| 6 hours | 4631 | -28% | -33% | 23% | -58% | -27% |
| 24 hours | 4464 | -32% | -57% | 17% | -68% | -32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2039 | -10% | -12% | 30% |
| 1 hour | Not trending | 2646 | -19% | -15% | 30% |
| 1 hour | Graduated | 4042 | -8% | -10% | 32% |
| 1 hour | Still bonding | 644 | -55% | -100% | 14% |
| 6 hours | Trending | 2014 | -24% | -31% | 23% |
| 6 hours | Not trending | 2612 | -30% | -36% | 23% |
| 6 hours | Graduated | 3992 | -22% | -28% | 25% |
| 6 hours | Still bonding | 635 | -62% | -100% | 10% |
| 24 hours | Trending | 1940 | -28% | -54% | 17% |
| 24 hours | Not trending | 2519 | -36% | -60% | 17% |
| 24 hours | Graduated | 3873 | -28% | -51% | 18% |
| 24 hours | Still bonding | 587 | -60% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1180 | -0% | -9% | 34% |
| 1 hour | Not copycat | 3510 | -20% | -16% | 28% |
| 6 hours | Copycat | 1175 | -17% | -27% | 23% |
| 6 hours | Not copycat | 3456 | -31% | -37% | 23% |
| 24 hours | Copycat | 1159 | -34% | -54% | 11% |
| 24 hours | Not copycat | 3305 | -32% | -58% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3015 | -9% | -12% | -20% | -29% | -37% | -56% |
| skip: top traders already selling | 1275 | -11% | -27% | -33% | -55% | -46% | -75% |
| skip: only … top traders still holding | 1056 | -32% | -43% | -42% | -67% | -44% | -79% |
| skip: coin is … min old | 879 | -3% | -7% | -10% | -19% | -20% | -45% |
| skip: liquidity only $… | 767 | -25% | -38% | -44% | -62% | -28% | -74% |
| skip: market cap $… outside range | 746 | -3% | -2% | -7% | -4% | -17% | -17% |
| skip: no DEX Screener price yet | 244 | - | - | - | - | - | - |
| skip: top traders only bought $… | 162 | -5% | -2% | -4% | -1% | -13% | -14% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -35% | -27% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $40.45 (-19.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
