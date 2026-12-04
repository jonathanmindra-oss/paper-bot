# Paper-trading scoreboard

Updated 2026-12-04 00:55 UTC. Fake money only.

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

**Alert scorecard** (418 FOMO alerts logged, 2 bought; 161 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 391 | -19% | -15% | 31% | +79% | -20% |
| 6 hours | 271 | -24% | -22% | 33% | -88% | -24% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 179 | -15% | -18% | 27% |
| 1 hour | Not trending | 212 | -23% | -12% | 35% |
| 1 hour | Graduated | 331 | -11% | -11% | 33% |
| 1 hour | Still bonding | 60 | -65% | -100% | 22% |
| 6 hours | Trending | 127 | -22% | -19% | 32% |
| 6 hours | Not trending | 144 | -27% | -28% | 34% |
| 6 hours | Graduated | 238 | -17% | -18% | 36% |
| 6 hours | Still bonding | 33 | -78% | -100% | 15% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 130 | -5% | -11% | 33% |
| 1 hour | Not copycat | 261 | -26% | -19% | 31% |
| 6 hours | Copycat | 87 | -22% | -24% | 29% |
| 6 hours | Not copycat | 184 | -26% | -20% | 35% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 161 | -13% | -21% | -36% | -36% | - | - |
| skip: top traders already selling | 107 | -24% | -27% | -46% | -67% | - | - |
| skip: market cap $… outside range | 84 | -0% | -1% | +6% | +5% | - | - |
| skip: only … top traders still holding | 80 | -47% | -58% | -40% | -65% | - | - |
| skip: coin is … min old | 72 | -4% | -5% | -16% | -9% | - | - |
| skip: liquidity only $… | 62 | -25% | -44% | -42% | -48% | - | - |
| skip: top traders only bought $… | 6 | +4% | +4% | +4% | +2% | - | - |
| skip: bought it recently | 2 | -18% | -18% | - | - | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $47.16 (-5.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
