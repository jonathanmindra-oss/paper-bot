# Paper-trading scoreboard

Updated 2026-12-05 19:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $95.45 (-4.6%) = cash $86.03 + open coins $9.42 (started $100.00)
- Closed trades: 6 | wins 1 | open 1
- Profit: -$4.41 | average win +$24.45 | average loss -$5.77
- Profit without the single best trade: -$28.86
- How trades ended: stop loss 5, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| pode | 12-05 19:00 | $9.56 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 23:10 | Suzy | -$5.11 | stop loss (-42%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |

**Alert scorecard** (1140 FOMO alerts logged, 7 bought; 506 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1059 | -17% | -12% | 31% | +3% | -17% |
| 6 hours | 1002 | -30% | -30% | 25% | -42% | -30% |
| 24 hours | 680 | -33% | -55% | 16% | -66% | -33% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 1 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 435 | -14% | -14% | 29% |
| 1 hour | Not trending | 623 | -18% | -11% | 33% |
| 1 hour | Graduated | 929 | -10% | -10% | 33% |
| 1 hour | Still bonding | 130 | -62% | -100% | 18% |
| 6 hours | Trending | 420 | -26% | -27% | 23% |
| 6 hours | Not trending | 581 | -33% | -32% | 26% |
| 6 hours | Graduated | 880 | -24% | -23% | 27% |
| 6 hours | Still bonding | 122 | -74% | -100% | 9% |
| 24 hours | Trending | 291 | -12% | -52% | 16% |
| 24 hours | Not trending | 389 | -48% | -60% | 16% |
| 24 hours | Graduated | 589 | -27% | -52% | 17% |
| 24 hours | Still bonding | 91 | -72% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 320 | -9% | -11% | 35% |
| 1 hour | Not copycat | 739 | -20% | -14% | 29% |
| 6 hours | Copycat | 319 | -23% | -27% | 25% |
| 6 hours | Not copycat | 683 | -34% | -30% | 25% |
| 24 hours | Copycat | 213 | -22% | -54% | 12% |
| 24 hours | Not copycat | 467 | -38% | -56% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 506 | -10% | -15% | -29% | -33% | -45% | -74% |
| skip: top traders already selling | 272 | -26% | -29% | -47% | -58% | -62% | -75% |
| skip: coin is … min old | 223 | -1% | -6% | -1% | -8% | +8% | -45% |
| skip: only … top traders still holding | 211 | -44% | -49% | -53% | -69% | -52% | -86% |
| skip: market cap $… outside range | 186 | -1% | -1% | -1% | -3% | -18% | -14% |
| skip: liquidity only $… | 184 | -12% | -38% | -48% | -59% | -21% | -82% |
| skip: top traders only bought $… | 35 | +1% | -1% | -7% | -7% | -28% | -28% |
| skip: no DEX Screener price yet | 17 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -92% | -92% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | -70% | -70% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $38.60 (-22.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
