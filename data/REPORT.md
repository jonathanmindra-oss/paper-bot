# Paper-trading scoreboard

Updated 2026-12-15 21:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $70.41 (-29.6%) = cash $56.05 + open coins $14.36 (started $100.00)
- Closed trades: 16 | wins 2 | open 2
- Profit: -$29.95 | average win +$16.61 | average loss -$4.51
- Profit without the single best trade: -$54.40
- How trades ended: stop loss 13, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $7.00 | +23% |
| ODALL | 12-15 21:10 | $7.00 | -17% |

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

**Alert scorecard** (4316 FOMO alerts logged, 18 bought; 2473 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3858 | -15% | -14% | 30% | -25% | -15% |
| 6 hours | 3743 | -29% | -35% | 23% | -55% | -29% |
| 24 hours | 3610 | -33% | -58% | 17% | -71% | -32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1683 | -8% | -12% | 30% |
| 1 hour | Not trending | 2170 | -21% | -16% | 30% |
| 1 hour | Graduated | 3307 | -8% | -10% | 33% |
| 1 hour | Still bonding | 547 | -56% | -100% | 15% |
| 6 hours | Trending | 1633 | -24% | -31% | 24% |
| 6 hours | Not trending | 2105 | -32% | -39% | 23% |
| 6 hours | Graduated | 3206 | -23% | -29% | 26% |
| 6 hours | Still bonding | 533 | -65% | -100% | 10% |
| 24 hours | Trending | 1559 | -28% | -54% | 18% |
| 24 hours | Not trending | 2046 | -36% | -61% | 17% |
| 24 hours | Graduated | 3086 | -28% | -52% | 19% |
| 24 hours | Still bonding | 520 | -59% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 906 | +3% | -10% | 35% |
| 1 hour | Not copycat | 2952 | -21% | -16% | 29% |
| 6 hours | Copycat | 870 | -20% | -30% | 24% |
| 6 hours | Not copycat | 2873 | -31% | -37% | 23% |
| 24 hours | Copycat | 851 | -31% | -56% | 13% |
| 24 hours | Not copycat | 2759 | -33% | -59% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2473 | -10% | -12% | -22% | -33% | -39% | -61% |
| skip: top traders already selling | 1056 | -14% | -28% | -40% | -58% | -47% | -75% |
| skip: only … top traders still holding | 906 | -34% | -43% | -41% | -66% | -42% | -79% |
| skip: coin is … min old | 715 | -2% | -7% | -9% | -19% | -15% | -45% |
| skip: liquidity only $… | 661 | -22% | -36% | -42% | -61% | -39% | -73% |
| skip: market cap $… outside range | 559 | -2% | -1% | -4% | -2% | -10% | -10% |
| skip: no DEX Screener price yet | 229 | - | - | - | - | - | - |
| skip: top traders only bought $… | 153 | -5% | -2% | -3% | -1% | -13% | -13% |
| skip: already holding it | 13 | -33% | -22% | -65% | -76% | -71% | -87% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $39.72 (-20.6%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
