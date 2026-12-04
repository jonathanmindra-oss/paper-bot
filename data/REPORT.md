# Paper-trading scoreboard

Updated 2026-12-04 14:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $115.52 (+15.5%) = cash $107.01 + open coins $8.51 (started $100.00)
- Closed trades: 2 | wins 1 | open 1
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | -28% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (591 FOMO alerts logged, 3 bought; 274 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 561 | -17% | -14% | 31% | +54% | -18% |
| 6 hours | 527 | -32% | -37% | 28% | -0% | -32% |
| 24 hours | 164 | -22% | -27% | 23% | - | -22% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 238 | -14% | -15% | 26% |
| 1 hour | Not trending | 323 | -19% | -14% | 34% |
| 1 hour | Graduated | 482 | -10% | -10% | 32% |
| 1 hour | Still bonding | 79 | -62% | -100% | 22% |
| 6 hours | Trending | 224 | -26% | -31% | 29% |
| 6 hours | Not trending | 303 | -37% | -46% | 28% |
| 6 hours | Graduated | 451 | -25% | -27% | 32% |
| 6 hours | Still bonding | 76 | -75% | -100% | 9% |
| 24 hours | Trending | 80 | -12% | -26% | 18% |
| 24 hours | Not trending | 84 | -32% | -30% | 29% |
| 24 hours | Graduated | 146 | -13% | -19% | 26% |
| 24 hours | Still bonding | 18 | -99% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 180 | -8% | -9% | 35% |
| 1 hour | Not copycat | 381 | -22% | -22% | 29% |
| 6 hours | Copycat | 171 | -25% | -24% | 28% |
| 6 hours | Not copycat | 356 | -36% | -46% | 29% |
| 24 hours | Copycat | 42 | -39% | -32% | 10% |
| 24 hours | Not copycat | 122 | -16% | -22% | 28% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 274 | -12% | -18% | -38% | -43% | -47% | -61% |
| skip: top traders already selling | 140 | -30% | -28% | -52% | -71% | -58% | -64% |
| skip: market cap $… outside range | 122 | -0% | -1% | +6% | +4% | -8% | -7% |
| skip: only … top traders still holding | 120 | -52% | -70% | -55% | -80% | -26% | -77% |
| skip: coin is … min old | 91 | -4% | -7% | -13% | -9% | +34% | +3% |
| skip: liquidity only $… | 91 | +7% | -35% | -45% | -61% | -63% | -67% |
| skip: top traders only bought $… | 17 | +0% | +1% | +4% | +4% | +1% | +1% |
| skip: no DEX Screener price yet | 4 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.73 (-8.5%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
