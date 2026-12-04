# Paper-trading scoreboard

Updated 2026-12-04 06:45 UTC. Fake money only.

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

**Alert scorecard** (518 FOMO alerts logged, 2 bought; 243 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 484 | -16% | -14% | 32% | +79% | -17% |
| 6 hours | 407 | -33% | -36% | 27% | -0% | -33% |
| 24 hours | 51 | -16% | -28% | 24% | - | -16% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 210 | -17% | -18% | 25% |
| 1 hour | Not trending | 274 | -15% | -10% | 36% |
| 1 hour | Graduated | 408 | -8% | -10% | 33% |
| 1 hour | Still bonding | 76 | -61% | -100% | 22% |
| 6 hours | Trending | 187 | -32% | -36% | 26% |
| 6 hours | Not trending | 220 | -33% | -35% | 27% |
| 6 hours | Graduated | 343 | -26% | -26% | 29% |
| 6 hours | Still bonding | 64 | -71% | -100% | 11% |
| 24 hours | Trending | 30 | -24% | -36% | 17% |
| 24 hours | Not trending | 21 | -5% | -17% | 33% |
| 24 hours | Graduated | 49 | -13% | -27% | 24% |
| 24 hours | Still bonding | 2 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 165 | -7% | -10% | 35% |
| 1 hour | Not copycat | 319 | -21% | -21% | 30% |
| 6 hours | Copycat | 140 | -26% | -33% | 24% |
| 6 hours | Not copycat | 267 | -36% | -39% | 28% |
| 24 hours | Copycat | 7 | -44% | -44% | 0% |
| 24 hours | Not copycat | 44 | -12% | -26% | 27% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 243 | -14% | -19% | -34% | -34% | -41% | -61% |
| skip: top traders already selling | 128 | -27% | -28% | -56% | -71% | -44% | -36% |
| skip: only … top traders still holding | 110 | -50% | -58% | -48% | -67% | +40% | -51% |
| skip: market cap $… outside range | 98 | +0% | -1% | +5% | +4% | -7% | -13% |
| skip: coin is … min old | 80 | -4% | -7% | -16% | -13% | +24% | +9% |
| skip: liquidity only $… | 80 | +3% | -41% | -49% | -55% | -46% | -43% |
| skip: top traders only bought $… | 14 | +0% | +1% | +4% | +3% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $46.33 (-7.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
