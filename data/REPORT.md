# Paper-trading scoreboard

Updated 2026-12-16 22:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $59.62 (-40.4%) = cash $40.40 + open coins $19.22 (started $100.00)
- Closed trades: 18 | wins 2 | open 3
- Profit: -$39.56 | average win +$16.61 | average loss -$4.55
- Profit without the single best trade: -$64.01
- How trades ended: stop loss 15, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $7.00 | +10% |
| ODALL | 12-15 21:10 | $7.00 | -8% |
| REVV | 12-16 22:15 | $6.04 | -15% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |

**Alert scorecard** (4894 FOMO alerts logged, 21 bought; 2780 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4414 | -14% | -13% | 30% | -29% | -14% |
| 6 hours | 4292 | -27% | -33% | 23% | -54% | -27% |
| 24 hours | 3905 | -32% | -57% | 17% | -62% | -32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1925 | -9% | -12% | 30% |
| 1 hour | Not trending | 2484 | -18% | -14% | 30% |
| 1 hour | Graduated | 3827 | -8% | -10% | 33% |
| 1 hour | Still bonding | 583 | -57% | -100% | 15% |
| 6 hours | Trending | 1890 | -24% | -31% | 23% |
| 6 hours | Not trending | 2397 | -30% | -35% | 23% |
| 6 hours | Graduated | 3714 | -22% | -28% | 25% |
| 6 hours | Still bonding | 574 | -63% | -100% | 10% |
| 24 hours | Trending | 1710 | -28% | -54% | 18% |
| 24 hours | Not trending | 2190 | -36% | -60% | 17% |
| 24 hours | Graduated | 3352 | -28% | -51% | 18% |
| 24 hours | Still bonding | 549 | -58% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1148 | +1% | -9% | 35% |
| 1 hour | Not copycat | 3266 | -19% | -16% | 29% |
| 6 hours | Copycat | 1110 | -16% | -27% | 24% |
| 6 hours | Not copycat | 3182 | -31% | -37% | 23% |
| 24 hours | Copycat | 927 | -30% | -55% | 13% |
| 24 hours | Not copycat | 2978 | -33% | -58% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2780 | -9% | -12% | -21% | -31% | -39% | -60% |
| skip: top traders already selling | 1217 | -10% | -26% | -34% | -56% | -45% | -75% |
| skip: only … top traders still holding | 991 | -32% | -40% | -42% | -65% | -41% | -77% |
| skip: coin is … min old | 817 | -3% | -7% | -11% | -19% | -17% | -45% |
| skip: liquidity only $… | 725 | -23% | -36% | -42% | -62% | -39% | -74% |
| skip: market cap $… outside range | 713 | -3% | -2% | -7% | -4% | -12% | -12% |
| skip: no DEX Screener price yet | 236 | - | - | - | - | - | - |
| skip: top traders only bought $… | 155 | -5% | -2% | -4% | -1% | -13% | -15% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -35% | -27% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $38.49 (-23.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
