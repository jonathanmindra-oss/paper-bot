# Paper-trading scoreboard

Updated 2026-12-04 14:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $119.96 (+20.0%) = cash $107.01 + open coins $12.95 (started $100.00)
- Closed trades: 2 | wins 1 | open 1
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | +9% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (598 FOMO alerts logged, 3 bought; 275 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 563 | -17% | -14% | 31% | +54% | -17% |
| 6 hours | 530 | -32% | -36% | 28% | -0% | -32% |
| 24 hours | 171 | -22% | -26% | 23% | - | -22% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 238 | -14% | -15% | 26% |
| 1 hour | Not trending | 325 | -19% | -14% | 34% |
| 1 hour | Graduated | 484 | -10% | -10% | 33% |
| 1 hour | Still bonding | 79 | -62% | -100% | 22% |
| 6 hours | Trending | 224 | -26% | -31% | 29% |
| 6 hours | Not trending | 306 | -37% | -45% | 28% |
| 6 hours | Graduated | 454 | -25% | -28% | 32% |
| 6 hours | Still bonding | 76 | -75% | -100% | 9% |
| 24 hours | Trending | 82 | -12% | -25% | 17% |
| 24 hours | Not trending | 89 | -32% | -30% | 29% |
| 24 hours | Graduated | 153 | -13% | -17% | 26% |
| 24 hours | Still bonding | 18 | -99% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 180 | -8% | -9% | 35% |
| 1 hour | Not copycat | 383 | -22% | -22% | 29% |
| 6 hours | Copycat | 173 | -25% | -26% | 28% |
| 6 hours | Not copycat | 357 | -36% | -46% | 29% |
| 24 hours | Copycat | 43 | -38% | -30% | 12% |
| 24 hours | Not copycat | 128 | -17% | -20% | 27% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 275 | -12% | -18% | -38% | -43% | -42% | -60% |
| skip: top traders already selling | 142 | -30% | -28% | -52% | -71% | -60% | -64% |
| skip: market cap $… outside range | 125 | -0% | -1% | +5% | +4% | -7% | -7% |
| skip: only … top traders still holding | 122 | -52% | -70% | -55% | -80% | -27% | -77% |
| skip: coin is … min old | 91 | -4% | -6% | -12% | -9% | +34% | +3% |
| skip: liquidity only $… | 91 | +7% | -35% | -45% | -61% | -63% | -67% |
| skip: top traders only bought $… | 17 | +0% | +1% | +4% | +4% | +1% | +1% |
| skip: no DEX Screener price yet | 4 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.58 (-8.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
