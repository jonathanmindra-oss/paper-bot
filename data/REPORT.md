# Paper-trading scoreboard

Updated 2026-12-17 12:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $52.37 (-47.6%) = cash $38.36 + open coins $14.01 (started $100.00)
- Closed trades: 20 | wins 2 | open 2
- Profit: -$47.64 | average win +$16.61 | average loss -$4.49
- Profit without the single best trade: -$72.09
- How trades ended: stop loss 17, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $7.00 | +15% |
| ODALL | 12-15 21:10 | $7.00 | -14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |

**Alert scorecard** (5050 FOMO alerts logged, 22 bought; 2917 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4573 | -15% | -14% | 30% | -35% | -15% |
| 6 hours | 4553 | -28% | -33% | 23% | -58% | -28% |
| 24 hours | 4192 | -33% | -59% | 17% | -65% | -33% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1991 | -10% | -12% | 30% |
| 1 hour | Not trending | 2577 | -19% | -15% | 30% |
| 1 hour | Graduated | 3950 | -8% | -10% | 32% |
| 1 hour | Still bonding | 619 | -58% | -100% | 14% |
| 6 hours | Trending | 1983 | -24% | -31% | 23% |
| 6 hours | Not trending | 2565 | -31% | -36% | 23% |
| 6 hours | Graduated | 3938 | -22% | -28% | 25% |
| 6 hours | Still bonding | 611 | -64% | -100% | 10% |
| 24 hours | Trending | 1843 | -30% | -55% | 17% |
| 24 hours | Not trending | 2344 | -37% | -61% | 17% |
| 24 hours | Graduated | 3617 | -29% | -53% | 18% |
| 24 hours | Still bonding | 571 | -60% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1171 | -0% | -9% | 35% |
| 1 hour | Not copycat | 3402 | -20% | -17% | 28% |
| 6 hours | Copycat | 1170 | -17% | -27% | 24% |
| 6 hours | Not copycat | 3383 | -32% | -37% | 23% |
| 24 hours | Copycat | 1062 | -33% | -57% | 12% |
| 24 hours | Not copycat | 3130 | -34% | -60% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2917 | -9% | -12% | -20% | -29% | -38% | -59% |
| skip: top traders already selling | 1254 | -11% | -27% | -34% | -55% | -46% | -75% |
| skip: only … top traders still holding | 1028 | -34% | -43% | -43% | -67% | -42% | -78% |
| skip: coin is … min old | 849 | -3% | -7% | -10% | -19% | -18% | -45% |
| skip: liquidity only $… | 747 | -25% | -38% | -44% | -62% | -37% | -74% |
| skip: market cap $… outside range | 731 | -3% | -2% | -7% | -4% | -18% | -16% |
| skip: no DEX Screener price yet | 243 | - | - | - | - | - | - |
| skip: top traders only bought $… | 157 | -5% | -2% | -4% | -1% | -13% | -15% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -35% | -27% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $40.55 (-18.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
