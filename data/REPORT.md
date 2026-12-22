# Paper-trading scoreboard

Updated 2026-12-22 19:25 UTC. Fake money only.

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

**Alert scorecard** (6557 FOMO alerts logged, 23 bought; 4093 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5970 | -14% | -14% | 30% | -31% | -14% |
| 6 hours | 5899 | +56% | -33% | 23% | -53% | +56% |
| 24 hours | 5620 | +56% | -58% | 18% | -67% | +56% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2603 | -9% | -12% | 31% |
| 1 hour | Not trending | 3362 | -17% | -15% | 30% |
| 1 hour | Graduated | 5145 | -8% | -10% | 33% |
| 1 hour | Still bonding | 821 | -53% | -100% | 14% |
| 6 hours | Trending | 2563 | -23% | -31% | 23% |
| 6 hours | Not trending | 3331 | +116% | -36% | 23% |
| 6 hours | Graduated | 5078 | +74% | -28% | 25% |
| 6 hours | Still bonding | 817 | -62% | -100% | 11% |
| 24 hours | Trending | 2446 | -25% | -54% | 19% |
| 24 hours | Not trending | 3169 | +119% | -61% | 17% |
| 24 hours | Graduated | 4814 | +75% | -51% | 19% |
| 24 hours | Still bonding | 802 | -60% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1270 | -2% | -10% | 34% |
| 1 hour | Not copycat | 4700 | -17% | -15% | 29% |
| 6 hours | Copycat | 1268 | -18% | -27% | 23% |
| 6 hours | Not copycat | 4631 | +76% | -35% | 23% |
| 24 hours | Copycat | 1251 | -36% | -56% | 10% |
| 24 hours | Not copycat | 4369 | +82% | -59% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4093 | -7% | -10% | -16% | -26% | -32% | -54% |
| skip: top traders already selling | 1587 | -10% | -27% | -33% | -54% | -44% | -75% |
| skip: only … top traders still holding | 1394 | -30% | -38% | -41% | -63% | -43% | -77% |
| skip: coin is … min old | 1178 | -1% | -5% | -8% | -15% | -18% | -41% |
| skip: liquidity only $… | 1046 | -23% | -38% | -41% | -60% | -24% | -73% |
| skip: market cap $… outside range | 826 | -3% | -2% | +582% | -5% | +600% | -16% |
| skip: no DEX Screener price yet | 287 | - | - | - | - | - | - |
| skip: top traders only bought $… | 197 | -7% | -2% | -6% | -3% | -12% | -17% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -35% | -27% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $40.86 (-18.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
