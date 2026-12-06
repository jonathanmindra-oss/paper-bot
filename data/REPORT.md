# Paper-trading scoreboard

Updated 2026-12-06 00:45 UTC. Fake money only.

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

**Alert scorecard** (1246 FOMO alerts logged, 7 bought; 547 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1164 | -19% | -15% | 30% | -5% | -19% |
| 6 hours | 1077 | -31% | -31% | 24% | -42% | -31% |
| 24 hours | 815 | -31% | -51% | 18% | -71% | -30% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 475 | -15% | -18% | 27% |
| 1 hour | Not trending | 688 | -21% | -13% | 31% |
| 1 hour | Graduated | 1019 | -12% | -11% | 32% |
| 1 hour | Still bonding | 145 | -66% | -100% | 16% |
| 6 hours | Trending | 445 | -27% | -30% | 23% |
| 6 hours | Not trending | 631 | -34% | -32% | 25% |
| 6 hours | Graduated | 946 | -25% | -25% | 26% |
| 6 hours | Still bonding | 131 | -75% | -100% | 9% |
| 24 hours | Trending | 339 | -12% | -44% | 19% |
| 24 hours | Not trending | 476 | -44% | -54% | 18% |
| 24 hours | Graduated | 711 | -26% | -46% | 19% |
| 24 hours | Still bonding | 104 | -64% | -100% | 11% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 331 | -10% | -12% | 34% |
| 1 hour | Not copycat | 833 | -22% | -16% | 28% |
| 6 hours | Copycat | 320 | -23% | -27% | 25% |
| 6 hours | Not copycat | 757 | -35% | -32% | 23% |
| 24 hours | Copycat | 255 | -24% | -53% | 12% |
| 24 hours | Not copycat | 560 | -34% | -49% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 547 | -10% | -15% | -29% | -34% | -44% | -69% |
| skip: top traders already selling | 289 | -27% | -30% | -48% | -60% | -57% | -73% |
| skip: only … top traders still holding | 241 | -45% | -54% | -54% | -70% | -52% | -83% |
| skip: coin is … min old | 239 | -2% | -6% | -5% | -12% | +7% | -37% |
| skip: liquidity only $… | 216 | -20% | -41% | -49% | -65% | -20% | -77% |
| skip: market cap $… outside range | 186 | -1% | -1% | -1% | -3% | -16% | -13% |
| skip: top traders only bought $… | 40 | +3% | +0% | -8% | -8% | -23% | -24% |
| skip: no DEX Screener price yet | 23 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $38.94 (-22.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
