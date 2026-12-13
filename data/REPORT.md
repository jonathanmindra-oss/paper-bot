# Paper-trading scoreboard

Updated 2026-12-13 14:15 UTC. Fake money only.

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

**Alert scorecard** (3482 FOMO alerts logged, 15 bought; 1981 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3199 | -17% | -16% | 30% | -24% | -17% |
| 6 hours | 3172 | -29% | -36% | 23% | -53% | -29% |
| 24 hours | 3035 | -33% | -59% | 17% | -70% | -33% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1382 | -12% | -15% | 29% |
| 1 hour | Not trending | 1813 | -21% | -16% | 30% |
| 1 hour | Graduated | 2757 | -10% | -12% | 32% |
| 1 hour | Still bonding | 439 | -58% | -100% | 15% |
| 6 hours | Trending | 1373 | -26% | -33% | 23% |
| 6 hours | Not trending | 1795 | -32% | -39% | 23% |
| 6 hours | Graduated | 2737 | -24% | -30% | 25% |
| 6 hours | Still bonding | 432 | -63% | -100% | 11% |
| 24 hours | Trending | 1298 | -29% | -56% | 17% |
| 24 hours | Not trending | 1733 | -36% | -62% | 16% |
| 24 hours | Graduated | 2615 | -29% | -54% | 18% |
| 24 hours | Still bonding | 417 | -56% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 778 | -4% | -12% | 33% |
| 1 hour | Not copycat | 2421 | -21% | -18% | 29% |
| 6 hours | Copycat | 777 | -22% | -32% | 22% |
| 6 hours | Not copycat | 2395 | -32% | -39% | 23% |
| 24 hours | Copycat | 766 | -32% | -58% | 11% |
| 24 hours | Not copycat | 2269 | -33% | -60% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1981 | -11% | -14% | -23% | -35% | -38% | -65% |
| skip: top traders already selling | 855 | -21% | -29% | -41% | -60% | -51% | -78% |
| skip: only … top traders still holding | 789 | -33% | -42% | -41% | -67% | -41% | -79% |
| skip: coin is … min old | 572 | -2% | -7% | -10% | -16% | -12% | -45% |
| skip: liquidity only $… | 557 | -20% | -37% | -40% | -60% | -33% | -73% |
| skip: market cap $… outside range | 429 | -1% | -1% | -5% | -3% | -16% | -12% |
| skip: no DEX Screener price yet | 126 | - | - | - | - | - | - |
| skip: top traders only bought $… | 126 | -5% | -1% | -4% | -1% | -13% | -17% |
| skip: already holding it | 8 | -37% | -30% | -65% | -76% | -71% | -87% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |
| skip: already up …% since the alert | 2 | -67% | -67% | -79% | -79% | -90% | -90% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.69 (-16.6%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
