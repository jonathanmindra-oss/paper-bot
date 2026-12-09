# Paper-trading scoreboard

Updated 2026-12-09 11:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $89.42 (-10.6%) = cash $81.69 + open coins $7.73 (started $100.00)
- Closed trades: 10 | wins 2 | open 1
- Profit: -$9.58 | average win +$16.61 | average loss -$5.35
- Profit without the single best trade: -$34.03
- How trades ended: stop loss 8, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $8.73 | -11% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |

**Alert scorecard** (2159 FOMO alerts logged, 11 bought; 1105 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2000 | -18% | -17% | 29% | -16% | -18% |
| 6 hours | 1971 | -29% | -36% | 23% | -46% | -29% |
| 24 hours | 1772 | -29% | -55% | 18% | -67% | -29% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 835 | -13% | -16% | 28% |
| 1 hour | Not trending | 1164 | -22% | -18% | 30% |
| 1 hour | Graduated | 1707 | -11% | -13% | 32% |
| 1 hour | Still bonding | 293 | -60% | -100% | 15% |
| 6 hours | Trending | 826 | -22% | -32% | 23% |
| 6 hours | Not trending | 1144 | -34% | -40% | 23% |
| 6 hours | Graduated | 1684 | -23% | -30% | 26% |
| 6 hours | Still bonding | 287 | -62% | -100% | 8% |
| 24 hours | Trending | 758 | -16% | -53% | 19% |
| 24 hours | Not trending | 1013 | -39% | -60% | 17% |
| 24 hours | Graduated | 1520 | -26% | -49% | 20% |
| 24 hours | Still bonding | 252 | -48% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 500 | -5% | -12% | 35% |
| 1 hour | Not copycat | 1500 | -22% | -20% | 27% |
| 6 hours | Copycat | 494 | -17% | -27% | 28% |
| 6 hours | Not copycat | 1477 | -32% | -39% | 21% |
| 24 hours | Copycat | 477 | -16% | -53% | 17% |
| 24 hours | Not copycat | 1295 | -34% | -57% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1105 | -11% | -13% | -32% | -37% | -45% | -68% |
| skip: top traders already selling | 532 | -23% | -33% | -39% | -62% | -42% | -74% |
| skip: only … top traders still holding | 479 | -36% | -48% | -40% | -70% | -36% | -82% |
| skip: liquidity only $… | 381 | -19% | -38% | -43% | -58% | -25% | -72% |
| skip: coin is … min old | 366 | -4% | -8% | -10% | -16% | -23% | -46% |
| skip: market cap $… outside range | 255 | -1% | -1% | -2% | -1% | -12% | -10% |
| skip: top traders only bought $… | 69 | -3% | -1% | -2% | -3% | -8% | -19% |
| skip: no DEX Screener price yet | 59 | - | - | - | - | - | - |
| skip: already holding it | 4 | -52% | -49% | -79% | -86% | -92% | -93% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.17 (-15.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
