# Paper-trading scoreboard

Updated 2026-12-31 00:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $47.10 (-52.9%) = cash $47.10 + open coins $0.00 (started $100.00)
- Closed trades: 27 | wins 4 | open 0
- Profit: -$52.90 | average win +$10.04 | average loss -$4.05
- Profit without the single best trade: -$77.35
- How trades ended: stop loss 21, take profit 3, time limit 3

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 21:15 | ODALL | -$1.60 | time limit (-21%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |
| 12-20 18:50 | RUNES | +$5.97 | take profit (+120%) |
| 12-25 16:10 | KEKIUS | -$2.93 | stop loss (-50%) |
| 12-27 00:25 | DmGzd5vT | -$2.90 | stop loss (-52%) |
| 12-27 19:50 | CONK | -$2.67 | stop loss (-50%) |
| 12-30 04:10 | PS3 | -$2.11 | stop loss (-42%) |

**Alert scorecard** (9292 FOMO alerts logged, 27 bought; 5693 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8540 | -17% | -16% | 29% | -35% | -17% |
| 6 hours | 8412 | +28% | -38% | 22% | -57% | +28% |
| 24 hours | 8214 | +32% | -60% | 18% | -69% | +32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 6 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3760 | -11% | -13% | 31% |
| 1 hour | Not trending | 4775 | -22% | -20% | 28% |
| 1 hour | Graduated | 7298 | -10% | -12% | 32% |
| 1 hour | Still bonding | 1238 | -57% | -100% | 14% |
| 6 hours | Trending | 3712 | -26% | -33% | 23% |
| 6 hours | Not trending | 4695 | +70% | -44% | 21% |
| 6 hours | Graduated | 7189 | +43% | -31% | 24% |
| 6 hours | Still bonding | 1219 | -65% | -100% | 11% |
| 24 hours | Trending | 3631 | -22% | -54% | 20% |
| 24 hours | Not trending | 4578 | +75% | -64% | 16% |
| 24 hours | Graduated | 7033 | +48% | -53% | 19% |
| 24 hours | Still bonding | 1177 | -66% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1629 | -4% | -10% | 34% |
| 1 hour | Not copycat | 6911 | -20% | -19% | 28% |
| 6 hours | Copycat | 1575 | -20% | -29% | 23% |
| 6 hours | Not copycat | 6837 | +39% | -41% | 22% |
| 24 hours | Copycat | 1527 | -37% | -59% | 11% |
| 24 hours | Not copycat | 6687 | +48% | -60% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5693 | -7% | -10% | -17% | -27% | -28% | -54% |
| skip: top traders already selling | 2306 | -14% | -30% | -39% | -61% | -48% | -78% |
| skip: only … top traders still holding | 2204 | -30% | -36% | -40% | -60% | -42% | -76% |
| skip: liquidity only $… | 1581 | -27% | -39% | -42% | -64% | +1% | -71% |
| skip: coin is … min old | 1523 | -2% | -6% | -11% | -17% | -18% | -41% |
| skip: market cap $… outside range | 980 | -3% | -1% | +497% | -4% | +498% | -16% |
| skip: no DEX Screener price yet | 347 | - | - | - | - | - | - |
| skip: top traders only bought $… | 290 | -10% | -3% | -12% | -7% | -18% | -21% |
| skip: already holding it | 19 | -24% | -20% | -45% | -52% | -43% | -65% |
| skip: coin launch time unknown | 9 | +19% | +22% | +49% | +62% | +116% | +21% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $44.63 (-10.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
