# Paper-trading scoreboard

Updated 2026-12-10 15:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $75.00 (-25.0%) = cash $69.52 + open coins $5.48 (started $100.00)
- Closed trades: 14 | wins 2 | open 1
- Profit: -$22.76 | average win +$16.61 | average loss -$4.67
- Profit without the single best trade: -$47.21
- How trades ended: stop loss 11, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| LHASO | 12-10 15:00 | $7.72 | -29% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |

**Alert scorecard** (2511 FOMO alerts logged, 15 bought; 1424 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2330 | -18% | -16% | 30% | -21% | -18% |
| 6 hours | 2297 | -28% | -35% | 24% | -51% | -28% |
| 24 hours | 2037 | -28% | -57% | 18% | -67% | -28% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 994 | -13% | -16% | 29% |
| 1 hour | Not trending | 1332 | -21% | -16% | 31% |
| 1 hour | Graduated | 1981 | -11% | -12% | 33% |
| 1 hour | Still bonding | 346 | -59% | -100% | 15% |
| 6 hours | Trending | 985 | -23% | -32% | 23% |
| 6 hours | Not trending | 1308 | -31% | -38% | 24% |
| 6 hours | Graduated | 1955 | -22% | -30% | 26% |
| 6 hours | Still bonding | 339 | -59% | -100% | 12% |
| 24 hours | Trending | 851 | -19% | -53% | 19% |
| 24 hours | Not trending | 1185 | -36% | -63% | 17% |
| 24 hours | Graduated | 1738 | -24% | -51% | 20% |
| 24 hours | Still bonding | 299 | -54% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 554 | -5% | -12% | 35% |
| 1 hour | Not copycat | 1776 | -22% | -18% | 28% |
| 6 hours | Copycat | 543 | -20% | -30% | 27% |
| 6 hours | Not copycat | 1754 | -30% | -37% | 23% |
| 24 hours | Copycat | 501 | -18% | -54% | 16% |
| 24 hours | Not copycat | 1536 | -32% | -61% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1424 | -10% | -13% | -22% | -35% | -41% | -69% |
| skip: top traders already selling | 614 | -24% | -33% | -41% | -64% | -45% | -76% |
| skip: only … top traders still holding | 555 | -36% | -45% | -39% | -68% | -33% | -81% |
| skip: coin is … min old | 431 | -3% | -7% | -6% | -14% | -13% | -46% |
| skip: liquidity only $… | 425 | -19% | -38% | -41% | -58% | -30% | -73% |
| skip: market cap $… outside range | 301 | -2% | -1% | -2% | -1% | -12% | -10% |
| skip: top traders only bought $… | 90 | -3% | -1% | -1% | +0% | -7% | -16% |
| skip: no DEX Screener price yet | 68 | - | - | - | - | - | - |
| skip: already holding it | 8 | -37% | -30% | -65% | -76% | -85% | -90% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.91 (-16.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
