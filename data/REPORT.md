# Paper-trading scoreboard

Updated 2026-12-04 21:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $110.02 (+10.0%) = cash $100.25 + open coins $9.77 (started $100.00)
- Closed trades: 3 | wins 1 | open 1
- Profit: +$12.14 | average win +$24.45 | average loss -$6.15
- Profit without the single best trade: -$12.31
- How trades ended: stop loss 2, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | -17% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |

**Alert scorecard** (745 FOMO alerts logged, 4 bought; 314 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 704 | -18% | -14% | 31% | +45% | -18% |
| 6 hours | 620 | -33% | -38% | 25% | -2% | -33% |
| 24 hours | 323 | -31% | -44% | 21% | -81% | -31% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 301 | -15% | -14% | 27% |
| 1 hour | Not trending | 403 | -20% | -14% | 34% |
| 1 hour | Graduated | 610 | -10% | -10% | 33% |
| 1 hour | Still bonding | 94 | -65% | -100% | 19% |
| 6 hours | Trending | 262 | -25% | -27% | 26% |
| 6 hours | Not trending | 358 | -39% | -47% | 25% |
| 6 hours | Graduated | 537 | -26% | -31% | 28% |
| 6 hours | Still bonding | 83 | -77% | -100% | 8% |
| 24 hours | Trending | 154 | -25% | -41% | 16% |
| 24 hours | Not trending | 169 | -37% | -46% | 26% |
| 24 hours | Graduated | 282 | -25% | -37% | 22% |
| 24 hours | Still bonding | 41 | -74% | -100% | 15% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 223 | -8% | -10% | 35% |
| 1 hour | Not copycat | 481 | -22% | -18% | 29% |
| 6 hours | Copycat | 205 | -25% | -32% | 25% |
| 6 hours | Not copycat | 415 | -37% | -45% | 25% |
| 24 hours | Copycat | 102 | -40% | -43% | 16% |
| 24 hours | Not copycat | 221 | -27% | -46% | 24% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 314 | -14% | -19% | -37% | -39% | -44% | -67% |
| skip: top traders already selling | 173 | -30% | -28% | -53% | -71% | -65% | -89% |
| skip: only … top traders still holding | 149 | -49% | -57% | -56% | -80% | -44% | -80% |
| skip: market cap $… outside range | 142 | -0% | -1% | +1% | +0% | -8% | -7% |
| skip: liquidity only $… | 124 | -6% | -40% | -47% | -65% | -68% | -72% |
| skip: coin is … min old | 117 | +0% | -6% | -6% | -10% | +14% | -41% |
| skip: top traders only bought $… | 20 | +3% | -0% | +1% | +4% | -10% | -16% |
| skip: no DEX Screener price yet | 11 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -88% | -88% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already up …% since the alert | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.81 (-14.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
