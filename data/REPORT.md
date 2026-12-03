# Paper-trading scoreboard

Updated 2026-12-03 21:45 UTC. Fake money only.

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

**Alert scorecard** (344 FOMO alerts logged, 2 bought; 127 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 307 | -20% | -14% | 30% | -39% | -20% |
| 6 hours | 207 | -20% | -18% | 37% | -88% | -19% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 144 | -19% | -18% | 26% |
| 1 hour | Not trending | 163 | -21% | -11% | 34% |
| 1 hour | Graduated | 270 | -14% | -11% | 32% |
| 1 hour | Still bonding | 37 | -71% | -100% | 19% |
| 6 hours | Trending | 100 | -16% | -11% | 36% |
| 6 hours | Not trending | 107 | -22% | -20% | 37% |
| 6 hours | Graduated | 186 | -11% | -6% | 41% |
| 6 hours | Still bonding | 21 | -99% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 100 | -9% | -13% | 31% |
| 1 hour | Not copycat | 207 | -26% | -17% | 30% |
| 6 hours | Copycat | 58 | -16% | -22% | 31% |
| 6 hours | Not copycat | 149 | -21% | -8% | 39% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 127 | -10% | -19% | -26% | -31% | - | - |
| skip: market cap $… outside range | 80 | -0% | -1% | +6% | +5% | - | - |
| skip: top traders already selling | 73 | -33% | -31% | -40% | -69% | - | - |
| skip: coin is … min old | 66 | -6% | -6% | -14% | -20% | - | - |
| skip: only … top traders still holding | 65 | -44% | -50% | -27% | -48% | - | - |
| skip: liquidity only $… | 48 | -32% | -52% | -40% | -49% | - | - |
| skip: top traders only bought $… | 5 | +3% | +3% | +11% | +11% | - | - |
| skip: bought it recently | 2 | - | - | - | - | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $47.77 (-4.5%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
