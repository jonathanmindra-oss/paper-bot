# Paper-trading scoreboard

Updated 2026-12-14 15:50 UTC. Fake money only.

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

**Alert scorecard** (3878 FOMO alerts logged, 15 bought; 2267 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3521 | -16% | -15% | 30% | -24% | -16% |
| 6 hours | 3497 | -28% | -36% | 23% | -53% | -28% |
| 24 hours | 3221 | -34% | -60% | 16% | -70% | -34% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1527 | -10% | -13% | 30% |
| 1 hour | Not trending | 1990 | -22% | -17% | 30% |
| 1 hour | Graduated | 3008 | -9% | -11% | 33% |
| 1 hour | Still bonding | 510 | -59% | -100% | 14% |
| 6 hours | Trending | 1514 | -24% | -32% | 23% |
| 6 hours | Not trending | 1979 | -32% | -40% | 23% |
| 6 hours | Graduated | 2989 | -23% | -30% | 25% |
| 6 hours | Still bonding | 505 | -64% | -100% | 10% |
| 24 hours | Trending | 1395 | -30% | -56% | 16% |
| 24 hours | Not trending | 1822 | -37% | -62% | 16% |
| 24 hours | Graduated | 2777 | -31% | -54% | 17% |
| 24 hours | Still bonding | 441 | -57% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 844 | -3% | -11% | 35% |
| 1 hour | Not copycat | 2677 | -21% | -18% | 29% |
| 6 hours | Copycat | 842 | -20% | -31% | 24% |
| 6 hours | Not copycat | 2655 | -31% | -39% | 23% |
| 24 hours | Copycat | 784 | -33% | -58% | 11% |
| 24 hours | Not copycat | 2437 | -35% | -61% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2267 | -10% | -13% | -22% | -33% | -40% | -66% |
| skip: top traders already selling | 946 | -19% | -28% | -39% | -57% | -51% | -76% |
| skip: only … top traders still holding | 853 | -33% | -41% | -40% | -65% | -42% | -79% |
| skip: coin is … min old | 639 | -2% | -7% | -9% | -19% | -15% | -46% |
| skip: liquidity only $… | 621 | -21% | -36% | -41% | -59% | -36% | -73% |
| skip: market cap $… outside range | 479 | -2% | -1% | -4% | -2% | -17% | -12% |
| skip: no DEX Screener price yet | 170 | - | - | - | - | - | - |
| skip: top traders only bought $… | 141 | -5% | -2% | -2% | -0% | -13% | -15% |
| skip: already holding it | 8 | -37% | -30% | -65% | -76% | -71% | -87% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -90% | -90% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.33 (-17.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
