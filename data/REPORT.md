# Paper-trading scoreboard

Updated 2026-12-05 02:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $107.90 (+7.9%) = cash $92.01 + open coins $15.89 (started $100.00)
- Closed trades: 5 | wins 1 | open 1
- Profit: +$2.23 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$22.22
- How trades ended: stop loss 4, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 56A4As1E | 12-05 01:55 | $10.22 | +56% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |

**Alert scorecard** (879 FOMO alerts logged, 6 bought; 391 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 825 | -18% | -14% | 31% | +23% | -18% |
| 6 hours | 695 | -34% | -38% | 24% | -21% | -34% |
| 24 hours | 420 | -26% | -54% | 18% | -81% | -26% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 341 | -16% | -15% | 27% |
| 1 hour | Not trending | 484 | -19% | -13% | 33% |
| 1 hour | Graduated | 720 | -11% | -10% | 32% |
| 1 hour | Still bonding | 105 | -61% | -100% | 20% |
| 6 hours | Trending | 294 | -25% | -30% | 25% |
| 6 hours | Not trending | 401 | -40% | -47% | 24% |
| 6 hours | Graduated | 602 | -27% | -30% | 27% |
| 6 hours | Still bonding | 93 | -78% | -100% | 8% |
| 24 hours | Trending | 192 | -11% | -54% | 15% |
| 24 hours | Not trending | 228 | -39% | -52% | 21% |
| 24 hours | Graduated | 355 | -19% | -48% | 19% |
| 24 hours | Still bonding | 65 | -64% | -100% | 12% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 258 | -9% | -11% | 34% |
| 1 hour | Not copycat | 567 | -22% | -16% | 29% |
| 6 hours | Copycat | 217 | -23% | -31% | 26% |
| 6 hours | Not copycat | 478 | -38% | -45% | 24% |
| 24 hours | Copycat | 146 | -16% | -49% | 14% |
| 24 hours | Not copycat | 274 | -32% | -55% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 391 | -12% | -18% | -39% | -42% | -36% | -73% |
| skip: top traders already selling | 206 | -29% | -28% | -52% | -68% | -66% | -74% |
| skip: market cap $… outside range | 174 | -1% | -1% | +0% | -1% | -10% | -7% |
| skip: only … top traders still holding | 169 | -47% | -54% | -56% | -80% | -38% | -78% |
| skip: liquidity only $… | 146 | -10% | -44% | -51% | -73% | -1% | -70% |
| skip: coin is … min old | 131 | +1% | -6% | -5% | -12% | +6% | -46% |
| skip: top traders only bought $… | 29 | +1% | -3% | +4% | +4% | -25% | -24% |
| skip: no DEX Screener price yet | 13 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $38.82 (-22.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
