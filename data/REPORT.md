# Paper-trading scoreboard

Updated 2026-12-22 18:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $57.71 (-42.3%) = cash $57.71 + open coins $0.00 (started $100.00)
- Closed trades: 23 | wins 4 | open 0
- Profit: -$42.29 | average win +$10.04 | average loss -$4.34
- Profit without the single best trade: -$66.74
- How trades ended: stop loss 17, take profit 3, time limit 3

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |
| 12-17 17:30 | ISO | +$0.98 | time limit (+16%) |
| 12-17 21:15 | ODALL | -$1.60 | time limit (-21%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |
| 12-20 18:50 | RUNES | +$5.97 | take profit (+120%) |

**Alert scorecard** (6531 FOMO alerts logged, 23 bought; 4076 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5960 | -14% | -14% | 30% | -31% | -14% |
| 6 hours | 5888 | +56% | -33% | 23% | -53% | +56% |
| 24 hours | 5596 | +56% | -58% | 18% | -67% | +57% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2597 | -9% | -12% | 31% |
| 1 hour | Not trending | 3358 | -17% | -15% | 30% |
| 1 hour | Graduated | 5135 | -7% | -10% | 33% |
| 1 hour | Still bonding | 821 | -53% | -100% | 14% |
| 6 hours | Trending | 2557 | -23% | -31% | 23% |
| 6 hours | Not trending | 3326 | +116% | -36% | 23% |
| 6 hours | Graduated | 5067 | +75% | -27% | 25% |
| 6 hours | Still bonding | 817 | -62% | -100% | 11% |
| 24 hours | Trending | 2437 | -25% | -53% | 19% |
| 24 hours | Not trending | 3154 | +120% | -61% | 17% |
| 24 hours | Graduated | 4792 | +76% | -51% | 19% |
| 24 hours | Still bonding | 800 | -60% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1270 | -2% | -10% | 34% |
| 1 hour | Not copycat | 4690 | -17% | -15% | 29% |
| 6 hours | Copycat | 1268 | -18% | -27% | 23% |
| 6 hours | Not copycat | 4620 | +76% | -35% | 23% |
| 24 hours | Copycat | 1251 | -36% | -56% | 10% |
| 24 hours | Not copycat | 4345 | +83% | -59% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4076 | -6% | -10% | -18% | -27% | -32% | -54% |
| skip: top traders already selling | 1575 | -10% | -27% | -33% | -54% | -44% | -75% |
| skip: only … top traders still holding | 1391 | -30% | -38% | -40% | -63% | -43% | -77% |
| skip: coin is … min old | 1174 | -1% | -5% | -8% | -15% | -18% | -41% |
| skip: liquidity only $… | 1039 | -23% | -38% | -41% | -60% | -24% | -73% |
| skip: market cap $… outside range | 826 | -3% | -2% | +583% | -5% | +601% | -16% |
| skip: no DEX Screener price yet | 287 | - | - | - | - | - | - |
| skip: top traders only bought $… | 197 | -7% | -2% | -6% | -3% | -12% | -17% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -35% | -27% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $40.64 (-18.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
