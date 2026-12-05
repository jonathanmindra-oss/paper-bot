# Paper-trading scoreboard

Updated 2026-12-05 05:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $95.59 (-4.4%) = cash $95.59 + open coins $0.00 (started $100.00)
- Closed trades: 6 | wins 1 | open 0
- Profit: -$4.41 | average win +$24.45 | average loss -$5.77
- Profit without the single best trade: -$28.86
- How trades ended: stop loss 5, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |

**Alert scorecard** (968 FOMO alerts logged, 6 bought; 424 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 919 | -17% | -12% | 31% | +3% | -17% |
| 6 hours | 775 | -33% | -36% | 24% | -31% | -33% |
| 24 hours | 476 | -31% | -55% | 18% | -81% | -30% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 390 | -15% | -15% | 28% |
| 1 hour | Not trending | 529 | -19% | -11% | 33% |
| 1 hour | Graduated | 807 | -11% | -10% | 33% |
| 1 hour | Still bonding | 112 | -62% | -100% | 19% |
| 6 hours | Trending | 332 | -26% | -29% | 24% |
| 6 hours | Not trending | 443 | -39% | -46% | 24% |
| 6 hours | Graduated | 674 | -27% | -30% | 26% |
| 6 hours | Still bonding | 101 | -75% | -100% | 10% |
| 24 hours | Trending | 209 | -16% | -55% | 14% |
| 24 hours | Not trending | 267 | -42% | -55% | 21% |
| 24 hours | Graduated | 400 | -23% | -51% | 19% |
| 24 hours | Still bonding | 76 | -69% | -100% | 11% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 299 | -10% | -11% | 35% |
| 1 hour | Not copycat | 620 | -20% | -15% | 30% |
| 6 hours | Copycat | 244 | -25% | -31% | 24% |
| 6 hours | Not copycat | 531 | -37% | -41% | 24% |
| 24 hours | Copycat | 164 | -21% | -51% | 13% |
| 24 hours | Not copycat | 312 | -36% | -58% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 424 | -11% | -17% | -36% | -38% | -47% | -82% |
| skip: top traders already selling | 243 | -25% | -29% | -51% | -65% | -67% | -74% |
| skip: market cap $… outside range | 182 | -1% | -1% | -0% | -2% | -11% | -8% |
| skip: only … top traders still holding | 179 | -47% | -52% | -55% | -79% | -47% | -82% |
| skip: liquidity only $… | 157 | -10% | -40% | -51% | -73% | -10% | -72% |
| skip: coin is … min old | 153 | +0% | -6% | -6% | -18% | -1% | -51% |
| skip: top traders only bought $… | 30 | -3% | -4% | -1% | +2% | -32% | -49% |
| skip: no DEX Screener price yet | 13 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $40.18 (-19.6%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
