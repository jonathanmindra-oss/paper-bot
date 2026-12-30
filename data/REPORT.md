# Paper-trading scoreboard

Updated 2026-12-30 03:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $50.08 (-49.9%) = cash $44.29 + open coins $5.79 (started $100.00)
- Closed trades: 26 | wins 4 | open 1
- Profit: -$50.79 | average win +$10.04 | average loss -$4.13
- Profit without the single best trade: -$75.24
- How trades ended: stop loss 20, take profit 3, time limit 3

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PS3 | 12-30 03:10 | $4.92 | +18% |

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

**Alert scorecard** (8959 FOMO alerts logged, 27 bought; 5500 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8229 | -17% | -17% | 29% | -35% | -17% |
| 6 hours | 8155 | +29% | -38% | 22% | -55% | +29% |
| 24 hours | 8018 | +33% | -60% | 18% | -69% | +33% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 6 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3633 | -11% | -13% | 31% |
| 1 hour | Not trending | 4591 | -22% | -20% | 28% |
| 1 hour | Graduated | 7044 | -10% | -12% | 32% |
| 1 hour | Still bonding | 1181 | -58% | -100% | 14% |
| 6 hours | Trending | 3597 | -26% | -33% | 23% |
| 6 hours | Not trending | 4553 | +73% | -44% | 21% |
| 6 hours | Graduated | 6992 | +45% | -31% | 24% |
| 6 hours | Still bonding | 1159 | -67% | -100% | 10% |
| 24 hours | Trending | 3536 | -24% | -55% | 19% |
| 24 hours | Not trending | 4477 | +78% | -63% | 16% |
| 24 hours | Graduated | 6879 | +49% | -53% | 19% |
| 24 hours | Still bonding | 1135 | -66% | -100% | 8% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1530 | -4% | -10% | 34% |
| 1 hour | Not copycat | 6699 | -20% | -19% | 28% |
| 6 hours | Copycat | 1517 | -20% | -29% | 23% |
| 6 hours | Not copycat | 6638 | +40% | -41% | 22% |
| 24 hours | Copycat | 1483 | -38% | -60% | 11% |
| 24 hours | Not copycat | 6535 | +49% | -60% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5500 | -7% | -10% | -16% | -27% | -28% | -54% |
| skip: top traders already selling | 2227 | -15% | -30% | -39% | -61% | -48% | -78% |
| skip: only … top traders still holding | 2084 | -30% | -37% | -42% | -61% | -43% | -76% |
| skip: liquidity only $… | 1536 | -27% | -39% | -42% | -64% | +2% | -71% |
| skip: coin is … min old | 1483 | -2% | -5% | -10% | -16% | -20% | -41% |
| skip: market cap $… outside range | 951 | -3% | -2% | +511% | -5% | +510% | -17% |
| skip: no DEX Screener price yet | 342 | - | - | - | - | - | - |
| skip: top traders only bought $… | 278 | -11% | -3% | -12% | -7% | -19% | -23% |
| skip: already holding it | 17 | -22% | -16% | -36% | -41% | -43% | -65% |
| skip: coin launch time unknown | 8 | +24% | +24% | +56% | +63% | +116% | +21% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.92 (-14.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
