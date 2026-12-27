# Paper-trading scoreboard

Updated 2026-12-27 19:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $50.84 (-49.2%) = cash $46.69 + open coins $4.15 (started $100.00)
- Closed trades: 25 | wins 4 | open 1
- Profit: -$48.12 | average win +$10.04 | average loss -$4.20
- Profit without the single best trade: -$72.57
- How trades ended: stop loss 19, take profit 3, time limit 3

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| CONK | 12-27 17:40 | $5.19 | -20% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |
| 12-17 17:30 | ISO | +$0.98 | time limit (+16%) |
| 12-17 21:15 | ODALL | -$1.60 | time limit (-21%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |
| 12-20 18:50 | RUNES | +$5.97 | take profit (+120%) |
| 12-25 16:10 | KEKIUS | -$2.93 | stop loss (-50%) |
| 12-27 00:25 | DmGzd5vT | -$2.90 | stop loss (-52%) |

**Alert scorecard** (8326 FOMO alerts logged, 26 bought; 5009 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7632 | -17% | -16% | 29% | -35% | -17% |
| 6 hours | 7562 | +34% | -38% | 22% | -56% | +34% |
| 24 hours | 7339 | +39% | -59% | 18% | -68% | +40% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3394 | -11% | -13% | 31% |
| 1 hour | Not trending | 4233 | -22% | -20% | 28% |
| 1 hour | Graduated | 6556 | -10% | -12% | 32% |
| 1 hour | Still bonding | 1072 | -58% | -100% | 14% |
| 6 hours | Trending | 3353 | -27% | -34% | 22% |
| 6 hours | Not trending | 4204 | +82% | -43% | 22% |
| 6 hours | Graduated | 6502 | +50% | -31% | 24% |
| 6 hours | Still bonding | 1056 | -66% | -100% | 10% |
| 24 hours | Trending | 3256 | -24% | -55% | 19% |
| 24 hours | Not trending | 4078 | +90% | -62% | 17% |
| 24 hours | Graduated | 6306 | +56% | -52% | 19% |
| 24 hours | Still bonding | 1029 | -63% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1450 | -4% | -11% | 33% |
| 1 hour | Not copycat | 6182 | -20% | -18% | 28% |
| 6 hours | Copycat | 1448 | -21% | -30% | 22% |
| 6 hours | Not copycat | 6114 | +47% | -41% | 22% |
| 24 hours | Copycat | 1413 | -40% | -60% | 10% |
| 24 hours | Not copycat | 5926 | +58% | -59% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5009 | -7% | -10% | -17% | -27% | -33% | -55% |
| skip: top traders already selling | 2103 | -14% | -30% | -39% | -61% | -47% | -78% |
| skip: only … top traders still holding | 1862 | -31% | -40% | -42% | -63% | -42% | -77% |
| skip: liquidity only $… | 1416 | -29% | -40% | -43% | -64% | +5% | -72% |
| skip: coin is … min old | 1409 | -2% | -5% | -11% | -16% | -22% | -42% |
| skip: market cap $… outside range | 905 | -3% | -1% | +531% | -5% | +524% | -16% |
| skip: no DEX Screener price yet | 328 | - | - | - | - | - | - |
| skip: top traders only bought $… | 252 | -11% | -4% | -11% | -7% | -18% | -22% |
| skip: already holding it | 16 | -22% | -16% | -36% | -41% | -39% | -45% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |
| skip: coin launch time unknown | 3 | +9% | +17% | +59% | +62% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $44.50 (-11.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
