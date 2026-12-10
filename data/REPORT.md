# Paper-trading scoreboard

Updated 2026-12-10 01:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $79.13 (-20.9%) = cash $72.34 + open coins $6.79 (started $100.00)
- Closed trades: 13 | wins 2 | open 1
- Profit: -$19.19 | average win +$16.61 | average loss -$4.77
- Profit without the single best trade: -$43.64
- How trades ended: stop loss 10, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| DEKO | 12-09 23:45 | $8.47 | -19% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |

**Alert scorecard** (2385 FOMO alerts logged, 14 bought; 1208 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2195 | -18% | -17% | 30% | -21% | -18% |
| 6 hours | 2111 | -28% | -35% | 23% | -46% | -28% |
| 24 hours | 1927 | -30% | -56% | 18% | -67% | -30% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 941 | -13% | -16% | 28% |
| 1 hour | Not trending | 1250 | -22% | -17% | 30% |
| 1 hour | Graduated | 1866 | -11% | -13% | 32% |
| 1 hour | Still bonding | 326 | -61% | -100% | 14% |
| 6 hours | Trending | 886 | -22% | -32% | 23% |
| 6 hours | Not trending | 1221 | -32% | -39% | 23% |
| 6 hours | Graduated | 1798 | -22% | -30% | 25% |
| 6 hours | Still bonding | 310 | -62% | -100% | 10% |
| 24 hours | Trending | 813 | -19% | -53% | 19% |
| 24 hours | Not trending | 1113 | -38% | -60% | 18% |
| 24 hours | Graduated | 1648 | -26% | -50% | 20% |
| 24 hours | Still bonding | 279 | -51% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 515 | -5% | -12% | 35% |
| 1 hour | Not copycat | 1680 | -22% | -19% | 28% |
| 6 hours | Copycat | 501 | -18% | -28% | 28% |
| 6 hours | Not copycat | 1610 | -31% | -38% | 22% |
| 24 hours | Copycat | 481 | -16% | -53% | 16% |
| 24 hours | Not copycat | 1446 | -34% | -59% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1208 | -10% | -13% | -31% | -37% | -47% | -69% |
| skip: top traders already selling | 592 | -23% | -33% | -39% | -63% | -42% | -74% |
| skip: only … top traders still holding | 529 | -37% | -48% | -38% | -67% | -38% | -81% |
| skip: liquidity only $… | 402 | -19% | -38% | -44% | -59% | -28% | -72% |
| skip: coin is … min old | 399 | -4% | -8% | -7% | -16% | -21% | -46% |
| skip: market cap $… outside range | 285 | -1% | -1% | -2% | -1% | -12% | -10% |
| skip: top traders only bought $… | 84 | -1% | -0% | -1% | +0% | -8% | -18% |
| skip: no DEX Screener price yet | 68 | - | - | - | - | - | - |
| skip: already holding it | 8 | -37% | -30% | -79% | -86% | -85% | -90% |
| skip: bought it recently | 3 | -12% | -10% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.53 (-14.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
