# Paper-trading scoreboard

Updated 2026-12-27 00:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $53.44 (-46.6%) = cash $49.30 + open coins $4.14 (started $100.00)
- Closed trades: 24 | wins 4 | open 1
- Profit: -$45.22 | average win +$10.04 | average loss -$4.27
- Profit without the single best trade: -$69.67
- How trades ended: stop loss 18, take profit 3, time limit 3

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| DmGzd5vT | 12-26 23:40 | $5.48 | -24% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |
| 12-17 17:30 | ISO | +$0.98 | time limit (+16%) |
| 12-17 21:15 | ODALL | -$1.60 | time limit (-21%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |
| 12-20 18:50 | RUNES | +$5.97 | take profit (+120%) |
| 12-25 16:10 | KEKIUS | -$2.93 | stop loss (-50%) |

**Alert scorecard** (8121 FOMO alerts logged, 25 bought; 4937 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7437 | -16% | -16% | 30% | -34% | -16% |
| 6 hours | 7312 | +37% | -37% | 22% | -55% | +37% |
| 24 hours | 7053 | +43% | -58% | 18% | -68% | +43% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3298 | -11% | -13% | 31% |
| 1 hour | Not trending | 4134 | -21% | -19% | 29% |
| 1 hour | Graduated | 6398 | -10% | -12% | 32% |
| 1 hour | Still bonding | 1035 | -57% | -100% | 14% |
| 6 hours | Trending | 3245 | -27% | -34% | 22% |
| 6 hours | Not trending | 4062 | +87% | -42% | 22% |
| 6 hours | Graduated | 6286 | +53% | -31% | 24% |
| 6 hours | Still bonding | 1022 | -65% | -100% | 10% |
| 24 hours | Trending | 3130 | -23% | -54% | 19% |
| 24 hours | Not trending | 3918 | +95% | -61% | 17% |
| 24 hours | Graduated | 6083 | +59% | -51% | 19% |
| 24 hours | Still bonding | 966 | -62% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1442 | -3% | -11% | 33% |
| 1 hour | Not copycat | 5995 | -20% | -18% | 29% |
| 6 hours | Copycat | 1412 | -21% | -30% | 22% |
| 6 hours | Not copycat | 5900 | +50% | -39% | 22% |
| 24 hours | Copycat | 1383 | -39% | -59% | 10% |
| 24 hours | Not copycat | 5670 | +63% | -58% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4937 | -7% | -11% | -18% | -27% | -33% | -55% |
| skip: top traders already selling | 2056 | -13% | -29% | -37% | -59% | -46% | -77% |
| skip: only … top traders still holding | 1787 | -30% | -39% | -41% | -63% | -41% | -76% |
| skip: coin is … min old | 1393 | -2% | -5% | -11% | -17% | -21% | -41% |
| skip: liquidity only $… | 1371 | -29% | -41% | -43% | -65% | +7% | -71% |
| skip: market cap $… outside range | 901 | -3% | -1% | +531% | -5% | +529% | -16% |
| skip: no DEX Screener price yet | 327 | - | - | - | - | - | - |
| skip: top traders only bought $… | 241 | -10% | -3% | -10% | -5% | -17% | -20% |
| skip: already holding it | 14 | -22% | -16% | -36% | -41% | -39% | -45% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $43.72 (-12.6%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
