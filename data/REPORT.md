# Paper-trading scoreboard

Updated 2026-12-06 00:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $91.64 (-8.4%) = cash $91.64 + open coins $0.00 (started $100.00)
- Closed trades: 7 | wins 1 | open 0
- Profit: -$8.36 | average win +$24.45 | average loss -$5.47
- Profit without the single best trade: -$32.81
- How trades ended: stop loss 6, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |

**Alert scorecard** (1231 FOMO alerts logged, 7 bought; 538 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1153 | -18% | -14% | 30% | -5% | -18% |
| 6 hours | 1059 | -31% | -30% | 24% | -42% | -31% |
| 24 hours | 796 | -31% | -53% | 18% | -71% | -30% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 471 | -15% | -18% | 27% |
| 1 hour | Not trending | 681 | -21% | -13% | 32% |
| 1 hour | Graduated | 1011 | -12% | -11% | 32% |
| 1 hour | Still bonding | 142 | -65% | -100% | 16% |
| 6 hours | Trending | 435 | -26% | -27% | 23% |
| 6 hours | Not trending | 623 | -34% | -32% | 25% |
| 6 hours | Graduated | 929 | -25% | -24% | 26% |
| 6 hours | Still bonding | 130 | -75% | -100% | 9% |
| 24 hours | Trending | 338 | -12% | -44% | 19% |
| 24 hours | Not trending | 458 | -45% | -55% | 18% |
| 24 hours | Graduated | 693 | -26% | -47% | 19% |
| 24 hours | Still bonding | 103 | -63% | -100% | 11% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 327 | -10% | -11% | 34% |
| 1 hour | Not copycat | 826 | -22% | -16% | 28% |
| 6 hours | Copycat | 320 | -23% | -27% | 25% |
| 6 hours | Not copycat | 739 | -34% | -31% | 24% |
| 24 hours | Copycat | 249 | -24% | -53% | 12% |
| 24 hours | Not copycat | 547 | -34% | -51% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 538 | -9% | -14% | -29% | -33% | -44% | -69% |
| skip: top traders already selling | 286 | -27% | -30% | -48% | -59% | -58% | -75% |
| skip: coin is … min old | 239 | -2% | -6% | -4% | -11% | +8% | -39% |
| skip: only … top traders still holding | 237 | -44% | -51% | -54% | -70% | -52% | -83% |
| skip: liquidity only $… | 213 | -19% | -41% | -48% | -59% | -19% | -77% |
| skip: market cap $… outside range | 186 | -1% | -1% | -1% | -3% | -16% | -12% |
| skip: top traders only bought $… | 40 | +3% | +0% | -8% | -8% | -23% | -24% |
| skip: no DEX Screener price yet | 18 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $38.54 (-22.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
