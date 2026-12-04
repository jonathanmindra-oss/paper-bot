# Paper-trading scoreboard

Updated 2026-12-04 00:40 UTC. Fake money only.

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

**Alert scorecard** (417 FOMO alerts logged, 2 bought; 158 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 381 | -19% | -15% | 32% | +79% | -20% |
| 6 hours | 263 | -25% | -22% | 33% | -88% | -25% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 174 | -15% | -18% | 28% |
| 1 hour | Not trending | 207 | -23% | -11% | 35% |
| 1 hour | Graduated | 322 | -11% | -11% | 34% |
| 1 hour | Still bonding | 59 | -66% | -100% | 22% |
| 6 hours | Trending | 125 | -21% | -19% | 32% |
| 6 hours | Not trending | 138 | -28% | -30% | 33% |
| 6 hours | Graduated | 232 | -17% | -18% | 36% |
| 6 hours | Still bonding | 31 | -84% | -100% | 10% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 125 | -5% | -11% | 34% |
| 1 hour | Not copycat | 256 | -26% | -19% | 31% |
| 6 hours | Copycat | 84 | -23% | -33% | 27% |
| 6 hours | Not copycat | 179 | -26% | -20% | 35% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 158 | -13% | -21% | -36% | -36% | - | - |
| skip: top traders already selling | 107 | -25% | -27% | -45% | -66% | - | - |
| skip: market cap $… outside range | 84 | -0% | -1% | +6% | +5% | - | - |
| skip: only … top traders still holding | 79 | -47% | -59% | -40% | -65% | - | - |
| skip: coin is … min old | 72 | -5% | -6% | -17% | -18% | - | - |
| skip: liquidity only $… | 62 | -25% | -45% | -42% | -49% | - | - |
| skip: top traders only bought $… | 6 | +4% | +4% | +4% | +2% | - | - |
| skip: bought it recently | 2 | -18% | -18% | - | - | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $47.14 (-5.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
