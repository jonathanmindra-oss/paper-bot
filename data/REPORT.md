# Paper-trading scoreboard

Updated 2026-12-11 15:40 UTC. Fake money only.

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

**Alert scorecard** (2930 FOMO alerts logged, 15 bought; 1661 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2717 | -17% | -17% | 30% | -24% | -17% |
| 6 hours | 2648 | -29% | -37% | 23% | -53% | -28% |
| 24 hours | 2346 | -28% | -58% | 18% | -70% | -28% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1170 | -13% | -17% | 28% |
| 1 hour | Not trending | 1543 | -20% | -16% | 31% |
| 1 hour | Graduated | 2330 | -10% | -13% | 32% |
| 1 hour | Still bonding | 384 | -58% | -100% | 14% |
| 6 hours | Trending | 1139 | -25% | -35% | 23% |
| 6 hours | Not trending | 1505 | -31% | -39% | 23% |
| 6 hours | Graduated | 2266 | -23% | -31% | 25% |
| 6 hours | Still bonding | 379 | -62% | -100% | 11% |
| 24 hours | Trending | 1002 | -22% | -54% | 19% |
| 24 hours | Not trending | 1340 | -33% | -62% | 18% |
| 24 hours | Graduated | 1997 | -24% | -52% | 20% |
| 24 hours | Still bonding | 346 | -51% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 680 | -3% | -13% | 35% |
| 1 hour | Not copycat | 2037 | -22% | -18% | 28% |
| 6 hours | Copycat | 649 | -20% | -34% | 25% |
| 6 hours | Not copycat | 1999 | -31% | -38% | 22% |
| 24 hours | Copycat | 558 | -23% | -57% | 14% |
| 24 hours | Not copycat | 1788 | -29% | -58% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1661 | -10% | -13% | -22% | -33% | -38% | -66% |
| skip: top traders already selling | 748 | -21% | -31% | -40% | -62% | -46% | -77% |
| skip: only … top traders still holding | 643 | -33% | -47% | -39% | -69% | -36% | -81% |
| skip: coin is … min old | 500 | -3% | -6% | -8% | -16% | -6% | -44% |
| skip: liquidity only $… | 487 | -19% | -38% | -40% | -58% | -28% | -72% |
| skip: market cap $… outside range | 342 | -2% | -1% | -4% | -2% | -13% | -10% |
| skip: top traders only bought $… | 107 | -4% | -1% | -4% | -1% | -8% | -12% |
| skip: no DEX Screener price yet | 75 | - | - | - | - | - | - |
| skip: already holding it | 8 | -37% | -30% | -65% | -76% | -71% | -87% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |
| skip: already up …% since the alert | 2 | -67% | -67% | -79% | -79% | -86% | -86% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $40.50 (-19.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
