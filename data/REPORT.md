# Paper-trading scoreboard

Updated 2026-12-04 21:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $104.87 (+4.9%) = cash $89.04 + open coins $15.83 (started $100.00)
- Closed trades: 3 | wins 1 | open 2
- Profit: +$12.14 | average win +$24.45 | average loss -$6.15
- Profit without the single best trade: -$12.31
- How trades ended: stop loss 2, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | -24% |
| qCAT | 12-04 21:35 | $11.21 | -39% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |

**Alert scorecard** (750 FOMO alerts logged, 5 bought; 315 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 707 | -17% | -14% | 31% | +45% | -18% |
| 6 hours | 625 | -33% | -39% | 25% | -2% | -33% |
| 24 hours | 329 | -32% | -46% | 21% | -81% | -31% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 301 | -15% | -14% | 27% |
| 1 hour | Not trending | 406 | -19% | -14% | 34% |
| 1 hour | Graduated | 612 | -10% | -10% | 33% |
| 1 hour | Still bonding | 95 | -62% | -100% | 20% |
| 6 hours | Trending | 266 | -26% | -27% | 25% |
| 6 hours | Not trending | 359 | -39% | -46% | 25% |
| 6 hours | Graduated | 542 | -27% | -31% | 27% |
| 6 hours | Still bonding | 83 | -77% | -100% | 8% |
| 24 hours | Trending | 157 | -26% | -42% | 15% |
| 24 hours | Not trending | 172 | -37% | -46% | 26% |
| 24 hours | Graduated | 287 | -26% | -39% | 22% |
| 24 hours | Still bonding | 42 | -75% | -100% | 14% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 224 | -8% | -10% | 36% |
| 1 hour | Not copycat | 483 | -22% | -18% | 29% |
| 6 hours | Copycat | 205 | -25% | -32% | 25% |
| 6 hours | Not copycat | 420 | -37% | -45% | 25% |
| 24 hours | Copycat | 103 | -41% | -44% | 16% |
| 24 hours | Not copycat | 226 | -28% | -48% | 23% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 315 | -14% | -19% | -37% | -39% | -44% | -66% |
| skip: top traders already selling | 174 | -30% | -28% | -53% | -71% | -65% | -89% |
| skip: only … top traders still holding | 151 | -49% | -57% | -56% | -80% | -45% | -82% |
| skip: market cap $… outside range | 142 | -0% | -1% | +1% | +0% | -8% | -7% |
| skip: liquidity only $… | 125 | -4% | -40% | -48% | -66% | -67% | -72% |
| skip: coin is … min old | 117 | +0% | -6% | -6% | -10% | +14% | -41% |
| skip: top traders only bought $… | 20 | +3% | -0% | +1% | +4% | -10% | -16% |
| skip: no DEX Screener price yet | 11 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -88% | -88% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -94% | -94% |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.85 (-14.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
