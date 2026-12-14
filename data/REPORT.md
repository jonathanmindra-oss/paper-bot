# Paper-trading scoreboard

Updated 2026-12-14 09:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $73.17 (-26.8%) = cash $73.17 + open coins $0.00 (started $100.00)
- Closed trades: 15 | wins 2 | open 0
- Profit: -$26.83 | average win +$16.61 | average loss -$4.62
- Profit without the single best trade: -$51.28
- How trades ended: stop loss 12, take profit 2, time limit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |

**Alert scorecard** (3820 FOMO alerts logged, 15 bought; 2217 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3487 | -16% | -15% | 30% | -24% | -16% |
| 6 hours | 3418 | -28% | -36% | 23% | -53% | -28% |
| 24 hours | 3177 | -34% | -59% | 16% | -70% | -34% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1509 | -10% | -13% | 31% |
| 1 hour | Not trending | 1974 | -22% | -17% | 30% |
| 1 hour | Graduated | 2980 | -9% | -11% | 33% |
| 1 hour | Still bonding | 504 | -59% | -100% | 14% |
| 6 hours | Trending | 1483 | -25% | -32% | 23% |
| 6 hours | Not trending | 1931 | -31% | -39% | 23% |
| 6 hours | Graduated | 2939 | -23% | -30% | 25% |
| 6 hours | Still bonding | 476 | -62% | -100% | 11% |
| 24 hours | Trending | 1376 | -30% | -56% | 16% |
| 24 hours | Not trending | 1797 | -37% | -62% | 16% |
| 24 hours | Graduated | 2741 | -30% | -54% | 17% |
| 24 hours | Still bonding | 433 | -56% | -100% | 11% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 839 | -3% | -11% | 34% |
| 1 hour | Not copycat | 2648 | -21% | -18% | 29% |
| 6 hours | Copycat | 825 | -20% | -31% | 23% |
| 6 hours | Not copycat | 2593 | -31% | -39% | 23% |
| 24 hours | Copycat | 777 | -33% | -58% | 11% |
| 24 hours | Not copycat | 2400 | -34% | -60% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2217 | -10% | -13% | -22% | -34% | -40% | -66% |
| skip: top traders already selling | 938 | -19% | -29% | -40% | -58% | -50% | -76% |
| skip: only … top traders still holding | 847 | -33% | -40% | -40% | -65% | -42% | -79% |
| skip: coin is … min old | 629 | -2% | -7% | -8% | -19% | -14% | -46% |
| skip: liquidity only $… | 613 | -20% | -36% | -40% | -59% | -35% | -73% |
| skip: market cap $… outside range | 467 | -2% | -1% | -5% | -2% | -17% | -12% |
| skip: no DEX Screener price yet | 162 | - | - | - | - | - | - |
| skip: top traders only bought $… | 135 | -5% | -2% | -2% | -0% | -13% | -15% |
| skip: already holding it | 8 | -37% | -30% | -65% | -76% | -71% | -87% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -90% | -90% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.12 (-17.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
