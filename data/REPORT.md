# Paper-trading scoreboard

Updated 2026-12-04 06:15 UTC. Fake money only.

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

**Alert scorecard** (506 FOMO alerts logged, 2 bought; 241 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 473 | -20% | -15% | 31% | +79% | -21% |
| 6 hours | 400 | -32% | -34% | 27% | -0% | -32% |
| 24 hours | 35 | -20% | -32% | 20% | - | -20% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 209 | -17% | -18% | 25% |
| 1 hour | Not trending | 264 | -23% | -12% | 35% |
| 1 hour | Graduated | 397 | -13% | -11% | 32% |
| 1 hour | Still bonding | 76 | -61% | -100% | 22% |
| 6 hours | Trending | 181 | -30% | -32% | 27% |
| 6 hours | Not trending | 219 | -33% | -36% | 27% |
| 6 hours | Graduated | 337 | -25% | -24% | 30% |
| 6 hours | Still bonding | 63 | -72% | -100% | 11% |
| 24 hours | Trending | 25 | -17% | -32% | 16% |
| 24 hours | Not trending | 10 | -27% | -25% | 30% |
| 24 hours | Graduated | 34 | -17% | -30% | 21% |
| 24 hours | Still bonding | 1 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 164 | -7% | -10% | 35% |
| 1 hour | Not copycat | 309 | -27% | -23% | 28% |
| 6 hours | Copycat | 137 | -26% | -32% | 24% |
| 6 hours | Not copycat | 263 | -35% | -36% | 29% |
| 24 hours | Copycat | 4 | -41% | -40% | 0% |
| 24 hours | Not copycat | 31 | -17% | -32% | 23% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 241 | -14% | -19% | -33% | -33% | -44% | -71% |
| skip: top traders already selling | 123 | -27% | -28% | -55% | -69% | -36% | -25% |
| skip: only … top traders still holding | 104 | -50% | -58% | -48% | -67% | +17% | -42% |
| skip: market cap $… outside range | 97 | +1% | -1% | +5% | +4% | -13% | -13% |
| skip: coin is … min old | 80 | -4% | -7% | -15% | -12% | +20% | +9% |
| skip: liquidity only $… | 80 | -24% | -47% | -49% | -55% | -42% | -41% |
| skip: top traders only bought $… | 14 | +1% | +1% | +4% | +3% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.83 (-8.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
