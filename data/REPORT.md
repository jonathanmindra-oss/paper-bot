# Paper-trading scoreboard

Updated 2026-12-04 06:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $118.90 (+18.9%) = cash $118.90 + open coins $0.00 (started $100.00)
- Closed trades: 2 | wins 1 | open 0
- Profit: +$18.90 | average win +$24.45 | average loss -$5.55
- Profit without the single best trade: -$5.55
- How trades ended: stop loss 1, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |

**Alert scorecard** (513 FOMO alerts logged, 2 bought; 242 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 479 | -17% | -14% | 31% | +79% | -18% |
| 6 hours | 406 | -33% | -35% | 27% | -0% | -33% |
| 24 hours | 43 | -13% | -32% | 23% | - | -13% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 209 | -17% | -18% | 25% |
| 1 hour | Not trending | 270 | -17% | -11% | 36% |
| 1 hour | Graduated | 403 | -9% | -10% | 33% |
| 1 hour | Still bonding | 76 | -61% | -100% | 22% |
| 6 hours | Trending | 186 | -32% | -35% | 26% |
| 6 hours | Not trending | 220 | -33% | -35% | 27% |
| 6 hours | Graduated | 342 | -25% | -26% | 30% |
| 6 hours | Still bonding | 64 | -71% | -100% | 11% |
| 24 hours | Trending | 27 | -20% | -32% | 15% |
| 24 hours | Not trending | 16 | -3% | -25% | 38% |
| 24 hours | Graduated | 41 | -9% | -28% | 24% |
| 24 hours | Still bonding | 2 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 164 | -7% | -10% | 35% |
| 1 hour | Not copycat | 315 | -23% | -21% | 30% |
| 6 hours | Copycat | 140 | -26% | -33% | 24% |
| 6 hours | Not copycat | 266 | -36% | -37% | 28% |
| 24 hours | Copycat | 6 | -51% | -48% | 0% |
| 24 hours | Not copycat | 37 | -7% | -27% | 27% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 242 | -14% | -19% | -34% | -33% | -42% | -71% |
| skip: top traders already selling | 126 | -27% | -28% | -56% | -70% | -43% | -36% |
| skip: only … top traders still holding | 108 | -50% | -58% | -48% | -67% | +52% | -42% |
| skip: market cap $… outside range | 97 | +1% | -1% | +5% | +4% | -14% | -14% |
| skip: coin is … min old | 80 | -4% | -7% | -16% | -13% | +24% | +9% |
| skip: liquidity only $… | 80 | -5% | -43% | -49% | -55% | -46% | -43% |
| skip: top traders only bought $… | 14 | -0% | +1% | +4% | +3% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $46.02 (-8.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
