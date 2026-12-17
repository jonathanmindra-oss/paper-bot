# Paper-trading scoreboard

Updated 2026-12-17 19:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $50.97 (-49.0%) = cash $46.34 + open coins $4.63 (started $100.00)
- Closed trades: 21 | wins 3 | open 1
- Profit: -$46.66 | average win +$11.40 | average loss -$4.49
- Profit without the single best trade: -$71.11
- How trades ended: stop loss 17, take profit 2, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ODALL | 12-15 21:10 | $7.00 | -34% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |
| 12-17 17:30 | ISO | +$0.98 | time limit (+16%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |

**Alert scorecard** (5111 FOMO alerts logged, 22 bought; 2963 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4634 | -15% | -14% | 30% | -35% | -15% |
| 6 hours | 4591 | -28% | -33% | 23% | -58% | -27% |
| 24 hours | 4371 | -34% | -57% | 17% | -65% | -33% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2017 | -9% | -12% | 30% |
| 1 hour | Not trending | 2612 | -19% | -15% | 30% |
| 1 hour | Graduated | 3995 | -8% | -10% | 32% |
| 1 hour | Still bonding | 635 | -54% | -100% | 15% |
| 6 hours | Trending | 1998 | -24% | -31% | 23% |
| 6 hours | Not trending | 2588 | -30% | -36% | 23% |
| 6 hours | Graduated | 3961 | -22% | -28% | 25% |
| 6 hours | Still bonding | 626 | -62% | -100% | 10% |
| 24 hours | Trending | 1911 | -30% | -54% | 17% |
| 24 hours | Not trending | 2455 | -37% | -60% | 17% |
| 24 hours | Graduated | 3792 | -30% | -52% | 18% |
| 24 hours | Still bonding | 575 | -60% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1175 | -0% | -9% | 35% |
| 1 hour | Not copycat | 3459 | -20% | -16% | 28% |
| 6 hours | Copycat | 1171 | -17% | -27% | 23% |
| 6 hours | Not copycat | 3420 | -31% | -37% | 23% |
| 24 hours | Copycat | 1141 | -33% | -54% | 11% |
| 24 hours | Not copycat | 3230 | -34% | -59% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2963 | -9% | -12% | -20% | -29% | -37% | -57% |
| skip: top traders already selling | 1263 | -11% | -27% | -34% | -55% | -46% | -75% |
| skip: only … top traders still holding | 1046 | -32% | -43% | -42% | -67% | -42% | -77% |
| skip: coin is … min old | 865 | -3% | -7% | -10% | -19% | -19% | -45% |
| skip: liquidity only $… | 757 | -25% | -38% | -44% | -62% | -37% | -74% |
| skip: market cap $… outside range | 737 | -3% | -2% | -7% | -4% | -17% | -17% |
| skip: no DEX Screener price yet | 243 | - | - | - | - | - | - |
| skip: top traders only bought $… | 159 | -5% | -2% | -4% | -1% | -13% | -14% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -35% | -27% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.37 (-17.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
