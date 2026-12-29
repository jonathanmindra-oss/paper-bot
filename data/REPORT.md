# Paper-trading scoreboard

Updated 2026-12-29 08:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $49.21 (-50.8%) = cash $49.21 + open coins $0.00 (started $100.00)
- Closed trades: 26 | wins 4 | open 0
- Profit: -$50.79 | average win +$10.04 | average loss -$4.13
- Profit without the single best trade: -$75.24
- How trades ended: stop loss 20, take profit 3, time limit 3

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 17:30 | ISO | +$0.98 | time limit (+16%) |
| 12-17 21:15 | ODALL | -$1.60 | time limit (-21%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |
| 12-20 18:50 | RUNES | +$5.97 | take profit (+120%) |
| 12-25 16:10 | KEKIUS | -$2.93 | stop loss (-50%) |
| 12-27 00:25 | DmGzd5vT | -$2.90 | stop loss (-52%) |
| 12-27 19:50 | CONK | -$2.67 | stop loss (-50%) |

**Alert scorecard** (8744 FOMO alerts logged, 26 bought; 5339 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8038 | -17% | -17% | 29% | -35% | -17% |
| 6 hours | 8016 | +30% | -38% | 22% | -55% | +30% |
| 24 hours | 7840 | +34% | -60% | 18% | -69% | +34% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 6 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3539 | -11% | -14% | 30% |
| 1 hour | Not trending | 4494 | -22% | -20% | 28% |
| 1 hour | Graduated | 6894 | -10% | -12% | 32% |
| 1 hour | Still bonding | 1140 | -58% | -100% | 14% |
| 6 hours | Trending | 3535 | -27% | -34% | 22% |
| 6 hours | Not trending | 4476 | +75% | -44% | 21% |
| 6 hours | Graduated | 6878 | +46% | -31% | 24% |
| 6 hours | Still bonding | 1134 | -67% | -100% | 10% |
| 24 hours | Trending | 3471 | -24% | -55% | 19% |
| 24 hours | Not trending | 4364 | +81% | -63% | 17% |
| 24 hours | Graduated | 6732 | +51% | -53% | 19% |
| 24 hours | Still bonding | 1104 | -66% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1491 | -4% | -11% | 33% |
| 1 hour | Not copycat | 6547 | -20% | -19% | 28% |
| 6 hours | Copycat | 1483 | -21% | -29% | 22% |
| 6 hours | Not copycat | 6533 | +41% | -42% | 21% |
| 24 hours | Copycat | 1468 | -40% | -60% | 10% |
| 24 hours | Not copycat | 6372 | +51% | -60% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5339 | -7% | -10% | -16% | -26% | -31% | -54% |
| skip: top traders already selling | 2190 | -15% | -30% | -39% | -61% | -48% | -78% |
| skip: only … top traders still holding | 2008 | -31% | -38% | -42% | -62% | -42% | -76% |
| skip: liquidity only $… | 1494 | -28% | -39% | -42% | -64% | +5% | -71% |
| skip: coin is … min old | 1464 | -2% | -5% | -11% | -17% | -23% | -42% |
| skip: market cap $… outside range | 928 | -3% | -2% | +517% | -5% | +514% | -17% |
| skip: no DEX Screener price yet | 336 | - | - | - | - | - | - |
| skip: top traders only bought $… | 269 | -11% | -3% | -12% | -8% | -20% | -23% |
| skip: already holding it | 16 | -22% | -16% | -36% | -41% | -43% | -65% |
| skip: coin launch time unknown | 7 | +24% | +24% | +56% | +63% | +261% | +259% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $43.36 (-13.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
