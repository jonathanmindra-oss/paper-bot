# Paper-trading scoreboard

Updated 2026-12-04 19:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $118.20 (+18.2%) = cash $95.12 + open coins $23.08 (started $100.00)
- Closed trades: 2 | wins 1 | open 2
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | +12% |
| CHAIN | 12-04 16:10 | $11.89 | -17% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (711 FOMO alerts logged, 4 bought; 310 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 674 | -19% | -15% | 30% | +45% | -19% |
| 6 hours | 568 | -32% | -35% | 27% | -2% | -32% |
| 24 hours | 278 | -26% | -36% | 23% | -95% | -26% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 288 | -16% | -15% | 26% |
| 1 hour | Not trending | 386 | -21% | -15% | 33% |
| 1 hour | Graduated | 584 | -12% | -11% | 32% |
| 1 hour | Still bonding | 90 | -65% | -100% | 19% |
| 6 hours | Trending | 240 | -26% | -27% | 27% |
| 6 hours | Not trending | 328 | -37% | -45% | 27% |
| 6 hours | Graduated | 489 | -25% | -27% | 30% |
| 6 hours | Still bonding | 79 | -76% | -100% | 9% |
| 24 hours | Trending | 132 | -18% | -34% | 17% |
| 24 hours | Not trending | 146 | -33% | -39% | 28% |
| 24 hours | Graduated | 244 | -19% | -29% | 24% |
| 24 hours | Still bonding | 34 | -77% | -100% | 15% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 213 | -10% | -11% | 34% |
| 1 hour | Not copycat | 461 | -23% | -20% | 28% |
| 6 hours | Copycat | 180 | -25% | -26% | 27% |
| 6 hours | Not copycat | 388 | -36% | -44% | 27% |
| 24 hours | Copycat | 89 | -39% | -37% | 17% |
| 24 hours | Not copycat | 189 | -19% | -33% | 26% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 310 | -13% | -18% | -37% | -40% | -43% | -68% |
| skip: top traders already selling | 169 | -30% | -28% | -52% | -71% | -63% | -74% |
| skip: only … top traders still holding | 143 | -49% | -57% | -55% | -81% | -41% | -79% |
| skip: market cap $… outside range | 135 | -1% | -1% | +3% | +2% | -7% | -6% |
| skip: liquidity only $… | 117 | -5% | -41% | -43% | -59% | -64% | -66% |
| skip: coin is … min old | 109 | -5% | -7% | -14% | -11% | +25% | -32% |
| skip: top traders only bought $… | 19 | -0% | -0% | +1% | +4% | -7% | -16% |
| skip: no DEX Screener price yet | 11 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -88% | -88% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $44.00 (-12.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
