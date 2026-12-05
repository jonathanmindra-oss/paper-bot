# Paper-trading scoreboard

Updated 2026-12-05 15:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $95.59 (-4.4%) = cash $95.59 + open coins $0.00 (started $100.00)
- Closed trades: 6 | wins 1 | open 0
- Profit: -$4.41 | average win +$24.45 | average loss -$5.77
- Profit without the single best trade: -$28.86
- How trades ended: stop loss 5, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |

**Alert scorecard** (1060 FOMO alerts logged, 6 bought; 492 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1013 | -16% | -12% | 31% | +3% | -17% |
| 6 hours | 968 | -30% | -31% | 25% | -42% | -30% |
| 24 hours | 624 | -32% | -55% | 17% | -60% | -32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 425 | -14% | -14% | 28% |
| 1 hour | Not trending | 587 | -19% | -11% | 33% |
| 1 hour | Graduated | 888 | -10% | -10% | 33% |
| 1 hour | Still bonding | 125 | -61% | -100% | 18% |
| 6 hours | Trending | 409 | -26% | -29% | 23% |
| 6 hours | Not trending | 559 | -33% | -33% | 26% |
| 6 hours | Graduated | 852 | -25% | -24% | 27% |
| 6 hours | Still bonding | 116 | -73% | -100% | 9% |
| 24 hours | Trending | 266 | -10% | -52% | 17% |
| 24 hours | Not trending | 358 | -48% | -60% | 17% |
| 24 hours | Graduated | 541 | -26% | -53% | 18% |
| 24 hours | Still bonding | 83 | -72% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 320 | -9% | -11% | 35% |
| 1 hour | Not copycat | 693 | -20% | -14% | 29% |
| 6 hours | Copycat | 312 | -23% | -27% | 25% |
| 6 hours | Not copycat | 656 | -34% | -31% | 25% |
| 24 hours | Copycat | 205 | -23% | -54% | 12% |
| 24 hours | Not copycat | 419 | -36% | -56% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 492 | -10% | -15% | -29% | -34% | -44% | -76% |
| skip: top traders already selling | 251 | -26% | -29% | -47% | -58% | -63% | -77% |
| skip: only … top traders still holding | 200 | -43% | -48% | -53% | -69% | -52% | -87% |
| skip: coin is … min old | 195 | +0% | -6% | -0% | -8% | +12% | -46% |
| skip: market cap $… outside range | 185 | -1% | -1% | -1% | -3% | -18% | -14% |
| skip: liquidity only $… | 171 | -12% | -38% | -48% | -60% | -17% | -77% |
| skip: top traders only bought $… | 32 | -2% | -2% | -7% | -7% | -28% | -28% |
| skip: no DEX Screener price yet | 15 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $37.81 (-24.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
