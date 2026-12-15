# Paper-trading scoreboard

Updated 2026-12-15 20:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $72.83 (-27.2%) = cash $63.05 + open coins $9.78 (started $100.00)
- Closed trades: 16 | wins 2 | open 1
- Profit: -$29.95 | average win +$16.61 | average loss -$4.51
- Profit without the single best trade: -$54.40
- How trades ended: stop loss 13, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $7.00 | +40% |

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

**Alert scorecard** (4273 FOMO alerts logged, 17 bought; 2469 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3824 | -17% | -15% | 30% | -25% | -17% |
| 6 hours | 3720 | -29% | -35% | 23% | -55% | -29% |
| 24 hours | 3596 | -33% | -58% | 17% | -71% | -32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1665 | -11% | -13% | 30% |
| 1 hour | Not trending | 2154 | -21% | -16% | 30% |
| 1 hour | Graduated | 3281 | -10% | -11% | 33% |
| 1 hour | Still bonding | 539 | -59% | -100% | 14% |
| 6 hours | Trending | 1615 | -24% | -31% | 24% |
| 6 hours | Not trending | 2100 | -32% | -39% | 23% |
| 6 hours | Graduated | 3183 | -23% | -29% | 26% |
| 6 hours | Still bonding | 533 | -65% | -100% | 10% |
| 24 hours | Trending | 1553 | -29% | -54% | 17% |
| 24 hours | Not trending | 2038 | -36% | -61% | 17% |
| 24 hours | Graduated | 3073 | -28% | -52% | 19% |
| 24 hours | Still bonding | 519 | -59% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 886 | -3% | -11% | 34% |
| 1 hour | Not copycat | 2938 | -21% | -16% | 29% |
| 6 hours | Copycat | 869 | -20% | -30% | 24% |
| 6 hours | Not copycat | 2851 | -31% | -38% | 23% |
| 24 hours | Copycat | 847 | -32% | -56% | 13% |
| 24 hours | Not copycat | 2749 | -33% | -59% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2469 | -10% | -12% | -22% | -32% | -39% | -62% |
| skip: top traders already selling | 1042 | -20% | -29% | -40% | -58% | -47% | -75% |
| skip: only … top traders still holding | 903 | -33% | -41% | -41% | -66% | -42% | -79% |
| skip: coin is … min old | 709 | -2% | -7% | -9% | -19% | -16% | -45% |
| skip: liquidity only $… | 658 | -21% | -36% | -42% | -61% | -39% | -73% |
| skip: market cap $… outside range | 556 | -2% | -1% | -4% | -2% | -10% | -10% |
| skip: no DEX Screener price yet | 220 | - | - | - | - | - | - |
| skip: top traders only bought $… | 153 | -4% | -2% | -3% | -1% | -13% | -13% |
| skip: already holding it | 9 | -33% | -22% | -65% | -76% | -71% | -87% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $39.88 (-20.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
