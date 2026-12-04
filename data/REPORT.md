# Paper-trading scoreboard

Updated 2026-12-04 06:00 UTC. Fake money only.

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

**Alert scorecard** (502 FOMO alerts logged, 2 bought; 240 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 467 | -21% | -15% | 30% | +79% | -22% |
| 6 hours | 392 | -32% | -34% | 28% | -0% | -32% |
| 24 hours | 27 | -17% | -33% | 22% | - | -17% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 207 | -17% | -18% | 25% |
| 1 hour | Not trending | 260 | -25% | -12% | 35% |
| 1 hour | Graduated | 394 | -13% | -11% | 32% |
| 1 hour | Still bonding | 73 | -67% | -100% | 22% |
| 6 hours | Trending | 179 | -30% | -32% | 27% |
| 6 hours | Not trending | 213 | -33% | -35% | 28% |
| 6 hours | Graduated | 332 | -24% | -24% | 30% |
| 6 hours | Still bonding | 60 | -74% | -100% | 12% |
| 24 hours | Trending | 20 | -11% | -36% | 20% |
| 24 hours | Not trending | 7 | -35% | -33% | 29% |
| 24 hours | Graduated | 26 | -14% | -32% | 23% |
| 24 hours | Still bonding | 1 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 163 | -7% | -10% | 35% |
| 1 hour | Not copycat | 304 | -29% | -23% | 28% |
| 6 hours | Copycat | 131 | -25% | -32% | 25% |
| 6 hours | Not copycat | 261 | -35% | -36% | 29% |
| 24 hours | Copycat | 4 | -41% | -40% | 0% |
| 24 hours | Not copycat | 23 | -13% | -33% | 26% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 240 | -13% | -19% | -34% | -34% | -46% | -81% |
| skip: top traders already selling | 121 | -27% | -28% | -55% | -69% | -36% | -28% |
| skip: only … top traders still holding | 102 | -50% | -59% | -48% | -67% | +17% | -42% |
| skip: market cap $… outside range | 97 | +1% | -1% | +5% | +5% | - | - |
| skip: coin is … min old | 80 | -4% | -7% | -15% | -11% | +14% | +7% |
| skip: liquidity only $… | 80 | -31% | -49% | -48% | -54% | -36% | -40% |
| skip: top traders only bought $… | 14 | +1% | +1% | +4% | +3% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.49 (-9.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
