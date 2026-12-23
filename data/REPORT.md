# Paper-trading scoreboard

Updated 2026-12-23 03:15 UTC. Fake money only.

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

**Alert scorecard** (6858 FOMO alerts logged, 23 bought; 4221 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 6244 | -14% | -14% | 30% | -31% | -14% |
| 6 hours | 6080 | +53% | -33% | 23% | -53% | +53% |
| 24 hours | 5797 | +53% | -57% | 18% | -67% | +54% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2739 | -9% | -12% | 31% |
| 1 hour | Not trending | 3500 | -18% | -16% | 30% |
| 1 hour | Graduated | 5384 | -8% | -10% | 33% |
| 1 hour | Still bonding | 856 | -52% | -100% | 15% |
| 6 hours | Trending | 2659 | -23% | -31% | 23% |
| 6 hours | Not trending | 3416 | +112% | -36% | 23% |
| 6 hours | Graduated | 5233 | +71% | -28% | 25% |
| 6 hours | Still bonding | 843 | -61% | -100% | 11% |
| 24 hours | Trending | 2513 | -26% | -54% | 19% |
| 24 hours | Not trending | 3279 | +114% | -60% | 17% |
| 24 hours | Graduated | 4983 | +72% | -51% | 19% |
| 24 hours | Still bonding | 810 | -60% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1318 | -2% | -10% | 34% |
| 1 hour | Not copycat | 4926 | -17% | -16% | 29% |
| 6 hours | Copycat | 1288 | -18% | -28% | 23% |
| 6 hours | Not copycat | 4792 | +72% | -36% | 23% |
| 24 hours | Copycat | 1264 | -36% | -56% | 10% |
| 24 hours | Not copycat | 4533 | +78% | -58% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4221 | -7% | -11% | -17% | -27% | -32% | -54% |
| skip: top traders already selling | 1707 | -10% | -27% | -33% | -55% | -43% | -74% |
| skip: only … top traders still holding | 1436 | -29% | -38% | -41% | -63% | -43% | -77% |
| skip: coin is … min old | 1213 | -1% | -5% | -8% | -15% | -19% | -41% |
| skip: liquidity only $… | 1104 | -23% | -37% | -42% | -62% | -25% | -74% |
| skip: market cap $… outside range | 854 | -3% | -1% | +574% | -5% | +582% | -17% |
| skip: no DEX Screener price yet | 298 | - | - | - | - | - | - |
| skip: top traders only bought $… | 204 | -7% | -2% | -7% | -4% | -13% | -17% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -35% | -27% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.17 (-15.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
