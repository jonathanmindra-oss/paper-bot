# Paper-trading scoreboard

Updated 2026-12-04 15:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $122.57 (+22.6%) = cash $107.01 + open coins $15.56 (started $100.00)
- Closed trades: 2 | wins 1 | open 1
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | +32% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (644 FOMO alerts logged, 3 bought; 285 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 595 | -18% | -14% | 30% | +54% | -18% |
| 6 hours | 540 | -32% | -35% | 28% | -0% | -32% |
| 24 hours | 204 | -28% | -30% | 22% | -95% | -27% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 255 | -15% | -15% | 26% |
| 1 hour | Not trending | 340 | -19% | -14% | 34% |
| 1 hour | Graduated | 514 | -10% | -10% | 32% |
| 1 hour | Still bonding | 81 | -62% | -100% | 21% |
| 6 hours | Trending | 228 | -26% | -29% | 28% |
| 6 hours | Not trending | 312 | -37% | -45% | 28% |
| 6 hours | Graduated | 463 | -25% | -27% | 31% |
| 6 hours | Still bonding | 77 | -76% | -100% | 9% |
| 24 hours | Trending | 97 | -21% | -28% | 14% |
| 24 hours | Not trending | 107 | -34% | -30% | 29% |
| 24 hours | Graduated | 183 | -19% | -20% | 25% |
| 24 hours | Still bonding | 21 | -99% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 187 | -9% | -10% | 34% |
| 1 hour | Not copycat | 408 | -21% | -19% | 29% |
| 6 hours | Copycat | 178 | -25% | -26% | 27% |
| 6 hours | Not copycat | 362 | -36% | -45% | 28% |
| 24 hours | Copycat | 56 | -41% | -34% | 14% |
| 24 hours | Not copycat | 148 | -23% | -26% | 25% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 285 | -11% | -18% | -37% | -41% | -35% | -41% |
| skip: top traders already selling | 153 | -31% | -29% | -52% | -71% | -64% | -90% |
| skip: only … top traders still holding | 135 | -51% | -61% | -55% | -82% | -28% | -90% |
| skip: market cap $… outside range | 127 | -1% | -2% | +5% | +4% | -8% | -7% |
| skip: liquidity only $… | 104 | +4% | -38% | -44% | -59% | -65% | -70% |
| skip: coin is … min old | 94 | -4% | -6% | -13% | -9% | +23% | -16% |
| skip: top traders only bought $… | 17 | -0% | -0% | +4% | +4% | +1% | +1% |
| skip: no DEX Screener price yet | 8 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | -95% | -95% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $44.78 (-10.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
