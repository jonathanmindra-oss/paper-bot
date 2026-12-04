# Paper-trading scoreboard

Updated 2026-12-04 09:45 UTC. Fake money only.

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

**Alert scorecard** (553 FOMO alerts logged, 2 bought; 254 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 532 | -17% | -15% | 30% | +79% | -18% |
| 6 hours | 447 | -30% | -32% | 29% | -0% | -30% |
| 24 hours | 97 | -24% | -33% | 22% | - | -24% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 224 | -15% | -18% | 25% |
| 1 hour | Not trending | 308 | -19% | -13% | 34% |
| 1 hour | Graduated | 456 | -10% | -11% | 32% |
| 1 hour | Still bonding | 76 | -61% | -100% | 22% |
| 6 hours | Trending | 201 | -31% | -32% | 26% |
| 6 hours | Not trending | 246 | -30% | -33% | 31% |
| 6 hours | Graduated | 379 | -23% | -22% | 32% |
| 6 hours | Still bonding | 68 | -73% | -100% | 10% |
| 24 hours | Trending | 56 | -26% | -30% | 16% |
| 24 hours | Not trending | 41 | -21% | -44% | 29% |
| 24 hours | Graduated | 92 | -20% | -27% | 23% |
| 24 hours | Still bonding | 5 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 175 | -8% | -10% | 34% |
| 1 hour | Not copycat | 357 | -22% | -24% | 29% |
| 6 hours | Copycat | 159 | -24% | -22% | 28% |
| 6 hours | Not copycat | 288 | -34% | -36% | 30% |
| 24 hours | Copycat | 20 | -51% | -82% | 10% |
| 24 hours | Not copycat | 77 | -17% | -26% | 25% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 254 | -12% | -18% | -39% | -41% | -46% | -51% |
| skip: top traders already selling | 139 | -29% | -28% | -52% | -69% | -58% | -63% |
| skip: only … top traders still holding | 115 | -52% | -70% | -47% | -65% | +16% | -48% |
| skip: market cap $… outside range | 107 | +0% | -1% | +7% | +5% | -6% | -7% |
| skip: coin is … min old | 86 | -4% | -7% | -15% | -11% | +10% | +3% |
| skip: liquidity only $… | 83 | +6% | -41% | -50% | -57% | -56% | -64% |
| skip: top traders only bought $… | 15 | +0% | +1% | +4% | +4% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | - | - |
| skip: already holding it | 1 | -38% | -38% | -88% | -88% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $45.30 (-9.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
