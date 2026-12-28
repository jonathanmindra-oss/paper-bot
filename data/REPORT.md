# Paper-trading scoreboard

Updated 2026-12-28 13:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $49.21 (-50.8%) = cash $49.21 + open coins $0.00 (started $100.00)
- Closed trades: 26 | wins 4 | open 0
- Profit: -$50.79 | average win +$10.04 | average loss -$4.13
- Profit without the single best trade: -$75.24
- How trades ended: stop loss 20, take profit 3, time limit 3

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 17:30 | ISO | +$0.98 | time limit (+16%) |
| 12-17 21:15 | ODALL | -$1.60 | time limit (-21%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |
| 12-20 18:50 | RUNES | +$5.97 | take profit (+120%) |
| 12-25 16:10 | KEKIUS | -$2.93 | stop loss (-50%) |
| 12-27 00:25 | DmGzd5vT | -$2.90 | stop loss (-52%) |
| 12-27 19:50 | CONK | -$2.67 | stop loss (-50%) |

**Alert scorecard** (8535 FOMO alerts logged, 26 bought; 5171 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7849 | -17% | -17% | 29% | -35% | -17% |
| 6 hours | 7836 | +31% | -38% | 22% | -55% | +31% |
| 24 hours | 7562 | +37% | -60% | 18% | -69% | +37% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 6 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3475 | -11% | -14% | 30% |
| 1 hour | Not trending | 4369 | -22% | -20% | 28% |
| 1 hour | Graduated | 6740 | -10% | -12% | 32% |
| 1 hour | Still bonding | 1105 | -59% | -100% | 13% |
| 6 hours | Trending | 3470 | -27% | -34% | 22% |
| 6 hours | Not trending | 4361 | +78% | -43% | 21% |
| 6 hours | Graduated | 6728 | +47% | -31% | 23% |
| 6 hours | Still bonding | 1104 | -67% | -100% | 10% |
| 24 hours | Trending | 3353 | -23% | -55% | 19% |
| 24 hours | Not trending | 4204 | +85% | -63% | 16% |
| 24 hours | Graduated | 6502 | +53% | -53% | 19% |
| 24 hours | Still bonding | 1056 | -64% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1470 | -4% | -11% | 33% |
| 1 hour | Not copycat | 6379 | -20% | -19% | 28% |
| 6 hours | Copycat | 1467 | -21% | -30% | 22% |
| 6 hours | Not copycat | 6369 | +43% | -42% | 21% |
| 24 hours | Copycat | 1448 | -40% | -60% | 10% |
| 24 hours | Not copycat | 6114 | +55% | -60% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5171 | -7% | -10% | -17% | -27% | -33% | -55% |
| skip: top traders already selling | 2140 | -15% | -30% | -39% | -61% | -48% | -78% |
| skip: only … top traders still holding | 1944 | -31% | -39% | -42% | -63% | -43% | -77% |
| skip: liquidity only $… | 1446 | -28% | -40% | -42% | -64% | +6% | -71% |
| skip: coin is … min old | 1442 | -2% | -5% | -11% | -17% | -22% | -42% |
| skip: market cap $… outside range | 918 | -3% | -2% | +521% | -5% | +524% | -16% |
| skip: no DEX Screener price yet | 330 | - | - | - | - | - | - |
| skip: top traders only bought $… | 261 | -11% | -3% | -12% | -7% | -20% | -23% |
| skip: already holding it | 16 | -22% | -16% | -36% | -41% | -39% | -45% |
| skip: coin launch time unknown | 6 | +20% | +22% | +59% | +62% | +261% | +259% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $43.04 (-13.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
