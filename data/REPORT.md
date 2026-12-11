# Paper-trading scoreboard

Updated 2026-12-11 10:05 UTC. Fake money only.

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

**Alert scorecard** (2848 FOMO alerts logged, 15 bought; 1624 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2631 | -17% | -17% | 30% | -24% | -17% |
| 6 hours | 2565 | -28% | -36% | 23% | -53% | -28% |
| 24 hours | 2302 | -27% | -57% | 19% | -68% | -27% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1134 | -13% | -17% | 28% |
| 1 hour | Not trending | 1493 | -21% | -17% | 31% |
| 1 hour | Graduated | 2249 | -10% | -13% | 32% |
| 1 hour | Still bonding | 379 | -58% | -100% | 14% |
| 6 hours | Trending | 1102 | -24% | -34% | 23% |
| 6 hours | Not trending | 1459 | -31% | -38% | 23% |
| 6 hours | Graduated | 2192 | -23% | -30% | 25% |
| 6 hours | Still bonding | 370 | -62% | -100% | 11% |
| 24 hours | Trending | 986 | -21% | -53% | 19% |
| 24 hours | Not trending | 1312 | -32% | -61% | 18% |
| 24 hours | Graduated | 1959 | -23% | -51% | 20% |
| 24 hours | Still bonding | 340 | -50% | -100% | 11% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 637 | -2% | -13% | 35% |
| 1 hour | Not copycat | 1994 | -22% | -19% | 28% |
| 6 hours | Copycat | 609 | -18% | -32% | 26% |
| 6 hours | Not copycat | 1956 | -31% | -38% | 22% |
| 24 hours | Copycat | 545 | -22% | -55% | 15% |
| 24 hours | Not copycat | 1757 | -29% | -58% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1624 | -10% | -13% | -22% | -33% | -40% | -67% |
| skip: top traders already selling | 729 | -22% | -33% | -40% | -63% | -45% | -77% |
| skip: only … top traders still holding | 618 | -32% | -46% | -38% | -67% | -35% | -80% |
| skip: coin is … min old | 485 | -4% | -7% | -8% | -16% | -5% | -43% |
| skip: liquidity only $… | 484 | -20% | -38% | -41% | -59% | -27% | -72% |
| skip: market cap $… outside range | 325 | -2% | -1% | -4% | -2% | -12% | -10% |
| skip: top traders only bought $… | 104 | -4% | -1% | -3% | -1% | -7% | -12% |
| skip: no DEX Screener price yet | 75 | - | - | - | - | - | - |
| skip: already holding it | 8 | -37% | -30% | -65% | -76% | -71% | -87% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |
| skip: already up …% since the alert | 2 | -67% | -67% | -79% | -79% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.14 (-17.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
