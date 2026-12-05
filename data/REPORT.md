# Paper-trading scoreboard

Updated 2026-12-05 06:15 UTC. Fake money only.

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

**Alert scorecard** (980 FOMO alerts logged, 6 bought; 431 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 931 | -17% | -12% | 31% | +3% | -17% |
| 6 hours | 804 | -33% | -35% | 24% | -31% | -33% |
| 24 hours | 494 | -30% | -55% | 17% | -81% | -30% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 393 | -15% | -15% | 28% |
| 1 hour | Not trending | 538 | -18% | -11% | 33% |
| 1 hour | Graduated | 818 | -11% | -10% | 33% |
| 1 hour | Still bonding | 113 | -62% | -100% | 19% |
| 6 hours | Trending | 339 | -26% | -29% | 24% |
| 6 hours | Not trending | 465 | -38% | -43% | 24% |
| 6 hours | Graduated | 700 | -27% | -30% | 26% |
| 6 hours | Still bonding | 104 | -74% | -100% | 10% |
| 24 hours | Trending | 211 | -11% | -55% | 14% |
| 24 hours | Not trending | 283 | -44% | -55% | 19% |
| 24 hours | Graduated | 418 | -23% | -53% | 18% |
| 24 hours | Still bonding | 76 | -69% | -100% | 11% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 301 | -10% | -11% | 35% |
| 1 hour | Not copycat | 630 | -20% | -15% | 29% |
| 6 hours | Copycat | 252 | -25% | -31% | 24% |
| 6 hours | Not copycat | 552 | -37% | -39% | 24% |
| 24 hours | Copycat | 165 | -22% | -51% | 13% |
| 24 hours | Not copycat | 329 | -34% | -60% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 431 | -11% | -17% | -36% | -37% | -46% | -82% |
| skip: top traders already selling | 244 | -25% | -29% | -51% | -66% | -68% | -76% |
| skip: market cap $… outside range | 182 | -1% | -1% | -1% | -3% | -12% | -8% |
| skip: only … top traders still holding | 181 | -46% | -50% | -55% | -79% | -48% | -82% |
| skip: coin is … min old | 160 | +0% | -6% | -6% | -18% | -1% | -51% |
| skip: liquidity only $… | 159 | -10% | -40% | -51% | -72% | -1% | -72% |
| skip: top traders only bought $… | 30 | -3% | -4% | -3% | -2% | -29% | -36% |
| skip: no DEX Screener price yet | 13 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $40.05 (-19.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
