# Paper-trading scoreboard

Updated 2026-12-20 20:25 UTC. Fake money only.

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

**Alert scorecard** (5846 FOMO alerts logged, 23 bought; 3554 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5326 | -14% | -14% | 30% | -31% | -14% |
| 6 hours | 5266 | -27% | -33% | 23% | -58% | -27% |
| 24 hours | 5048 | -29% | -57% | 18% | -68% | -29% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2326 | -9% | -12% | 30% |
| 1 hour | Not trending | 2995 | -18% | -16% | 29% |
| 1 hour | Graduated | 4565 | -8% | -10% | 33% |
| 1 hour | Still bonding | 757 | -54% | -100% | 14% |
| 6 hours | Trending | 2284 | -22% | -31% | 24% |
| 6 hours | Not trending | 2977 | -30% | -37% | 23% |
| 6 hours | Graduated | 4511 | -21% | -28% | 26% |
| 6 hours | Still bonding | 751 | -61% | -100% | 11% |
| 24 hours | Trending | 2192 | -23% | -52% | 20% |
| 24 hours | Not trending | 2851 | -34% | -61% | 17% |
| 24 hours | Graduated | 4339 | -24% | -51% | 19% |
| 24 hours | Still bonding | 705 | -58% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1233 | -2% | -10% | 34% |
| 1 hour | Not copycat | 4093 | -18% | -16% | 29% |
| 6 hours | Copycat | 1233 | -18% | -28% | 23% |
| 6 hours | Not copycat | 4033 | -29% | -36% | 24% |
| 24 hours | Copycat | 1223 | -35% | -56% | 11% |
| 24 hours | Not copycat | 3825 | -27% | -58% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3554 | -8% | -11% | -19% | -27% | -34% | -54% |
| skip: top traders already selling | 1403 | -11% | -27% | -33% | -55% | -43% | -75% |
| skip: only … top traders still holding | 1251 | -29% | -38% | -40% | -65% | -42% | -79% |
| skip: coin is … min old | 1008 | -2% | -6% | -8% | -16% | -16% | -41% |
| skip: liquidity only $… | 920 | -24% | -38% | -41% | -62% | -19% | -74% |
| skip: market cap $… outside range | 782 | -3% | -2% | -7% | -4% | -16% | -16% |
| skip: no DEX Screener price yet | 265 | - | - | - | - | - | - |
| skip: top traders only bought $… | 175 | -5% | -2% | -6% | -2% | -9% | -16% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -35% | -27% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.84 (-14.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
