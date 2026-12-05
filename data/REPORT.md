# Paper-trading scoreboard

Updated 2026-12-05 00:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $102.23 (+2.2%) = cash $102.23 + open coins $0.00 (started $100.00)
- Closed trades: 5 | wins 1 | open 0
- Profit: +$2.23 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$22.22
- How trades ended: stop loss 4, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |

**Alert scorecard** (842 FOMO alerts logged, 5 bought; 365 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 788 | -17% | -14% | 32% | +23% | -18% |
| 6 hours | 677 | -34% | -39% | 24% | -21% | -34% |
| 24 hours | 407 | -26% | -53% | 18% | -81% | -26% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 335 | -15% | -15% | 27% |
| 1 hour | Not trending | 453 | -19% | -13% | 35% |
| 1 hour | Graduated | 687 | -11% | -10% | 33% |
| 1 hour | Still bonding | 101 | -61% | -100% | 21% |
| 6 hours | Trending | 290 | -25% | -30% | 25% |
| 6 hours | Not trending | 387 | -40% | -49% | 24% |
| 6 hours | Graduated | 587 | -27% | -31% | 27% |
| 6 hours | Still bonding | 90 | -78% | -100% | 8% |
| 24 hours | Trending | 187 | -11% | -54% | 14% |
| 24 hours | Not trending | 220 | -39% | -51% | 21% |
| 24 hours | Graduated | 343 | -19% | -47% | 19% |
| 24 hours | Still bonding | 64 | -64% | -100% | 12% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 247 | -8% | -10% | 36% |
| 1 hour | Not copycat | 541 | -22% | -17% | 30% |
| 6 hours | Copycat | 213 | -23% | -31% | 25% |
| 6 hours | Not copycat | 464 | -39% | -45% | 24% |
| 24 hours | Copycat | 140 | -14% | -48% | 14% |
| 24 hours | Not copycat | 267 | -32% | -55% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 365 | -13% | -18% | -38% | -40% | -28% | -64% |
| skip: top traders already selling | 200 | -29% | -29% | -53% | -68% | -66% | -74% |
| skip: market cap $… outside range | 163 | -0% | -1% | +0% | -1% | -9% | -7% |
| skip: only … top traders still holding | 163 | -48% | -55% | -56% | -79% | -39% | -78% |
| skip: liquidity only $… | 141 | -8% | -42% | -51% | -73% | +1% | -69% |
| skip: coin is … min old | 124 | +2% | -5% | -6% | -16% | +6% | -48% |
| skip: top traders only bought $… | 29 | +1% | -3% | +1% | +4% | -12% | -18% |
| skip: no DEX Screener price yet | 12 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $39.92 (-20.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
