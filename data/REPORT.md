# Paper-trading scoreboard

Updated 2026-12-15 00:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $70.05 (-29.9%) = cash $70.05 + open coins $0.00 (started $100.00)
- Closed trades: 16 | wins 2 | open 0
- Profit: -$29.95 | average win +$16.61 | average loss -$4.51
- Profit without the single best trade: -$54.40
- How trades ended: stop loss 13, take profit 2, time limit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |

**Alert scorecard** (4041 FOMO alerts logged, 16 bought; 2387 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3629 | -17% | -15% | 30% | -27% | -17% |
| 6 hours | 3564 | -29% | -35% | 23% | -55% | -28% |
| 24 hours | 3359 | -34% | -59% | 16% | -70% | -34% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1570 | -10% | -13% | 30% |
| 1 hour | Not trending | 2054 | -22% | -16% | 30% |
| 1 hour | Graduated | 3101 | -10% | -11% | 33% |
| 1 hour | Still bonding | 524 | -58% | -100% | 15% |
| 6 hours | Trending | 1538 | -25% | -32% | 23% |
| 6 hours | Not trending | 2021 | -32% | -39% | 23% |
| 6 hours | Graduated | 3043 | -23% | -29% | 25% |
| 6 hours | Still bonding | 517 | -64% | -100% | 10% |
| 24 hours | Trending | 1463 | -30% | -55% | 17% |
| 24 hours | Not trending | 1892 | -37% | -62% | 16% |
| 24 hours | Graduated | 2899 | -30% | -54% | 17% |
| 24 hours | Still bonding | 457 | -57% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 858 | -3% | -11% | 34% |
| 1 hour | Not copycat | 2771 | -21% | -17% | 29% |
| 6 hours | Copycat | 845 | -20% | -31% | 23% |
| 6 hours | Not copycat | 2719 | -31% | -38% | 23% |
| 24 hours | Copycat | 813 | -32% | -57% | 12% |
| 24 hours | Not copycat | 2546 | -35% | -61% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2387 | -10% | -13% | -22% | -33% | -39% | -64% |
| skip: top traders already selling | 984 | -20% | -29% | -39% | -57% | -51% | -76% |
| skip: only … top traders still holding | 872 | -34% | -42% | -41% | -66% | -41% | -78% |
| skip: coin is … min old | 676 | -2% | -8% | -9% | -19% | -15% | -46% |
| skip: liquidity only $… | 631 | -21% | -37% | -42% | -60% | -37% | -73% |
| skip: market cap $… outside range | 499 | -2% | -1% | -4% | -2% | -16% | -12% |
| skip: no DEX Screener price yet | 204 | - | - | - | - | - | - |
| skip: top traders only bought $… | 145 | -4% | -2% | -3% | -1% | -13% | -13% |
| skip: already holding it | 8 | -37% | -30% | -65% | -76% | -71% | -87% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -90% | -90% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $39.67 (-20.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
