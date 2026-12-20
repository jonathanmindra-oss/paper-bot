# Paper-trading scoreboard

Updated 2026-12-20 18:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $56.59 (-43.4%) = cash $46.57 + open coins $10.02 (started $100.00)
- Closed trades: 22 | wins 3 | open 1
- Profit: -$48.26 | average win +$11.40 | average loss -$4.34
- Profit without the single best trade: -$72.71
- How trades ended: stop loss 17, take profit 2, time limit 3

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| RUNES | 12-20 17:25 | $5.17 | +95% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |
| 12-17 17:30 | ISO | +$0.98 | time limit (+16%) |
| 12-17 21:15 | ODALL | -$1.60 | time limit (-21%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |

**Alert scorecard** (5830 FOMO alerts logged, 23 bought; 3538 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5313 | -14% | -14% | 30% | -31% | -14% |
| 6 hours | 5254 | -27% | -33% | 23% | -58% | -26% |
| 24 hours | 5022 | -30% | -57% | 18% | -68% | -30% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2318 | -9% | -12% | 30% |
| 1 hour | Not trending | 2990 | -18% | -16% | 29% |
| 1 hour | Graduated | 4554 | -8% | -10% | 33% |
| 1 hour | Still bonding | 755 | -53% | -100% | 14% |
| 6 hours | Trending | 2278 | -22% | -31% | 24% |
| 6 hours | Not trending | 2971 | -30% | -37% | 23% |
| 6 hours | Graduated | 4506 | -21% | -28% | 26% |
| 6 hours | Still bonding | 744 | -61% | -100% | 11% |
| 24 hours | Trending | 2179 | -25% | -52% | 19% |
| 24 hours | Not trending | 2838 | -33% | -61% | 17% |
| 24 hours | Graduated | 4318 | -25% | -51% | 19% |
| 24 hours | Still bonding | 700 | -58% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1233 | -2% | -10% | 34% |
| 1 hour | Not copycat | 4080 | -18% | -16% | 29% |
| 6 hours | Copycat | 1233 | -18% | -28% | 23% |
| 6 hours | Not copycat | 4021 | -29% | -36% | 24% |
| 24 hours | Copycat | 1223 | -35% | -56% | 11% |
| 24 hours | Not copycat | 3799 | -28% | -58% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3538 | -8% | -11% | -19% | -28% | -36% | -54% |
| skip: top traders already selling | 1402 | -11% | -27% | -33% | -55% | -44% | -75% |
| skip: only … top traders still holding | 1250 | -29% | -38% | -40% | -65% | -42% | -79% |
| skip: coin is … min old | 1002 | -2% | -6% | -8% | -16% | -17% | -41% |
| skip: liquidity only $… | 918 | -24% | -38% | -40% | -61% | -21% | -74% |
| skip: market cap $… outside range | 779 | -3% | -2% | -7% | -4% | -16% | -16% |
| skip: no DEX Screener price yet | 263 | - | - | - | - | - | - |
| skip: top traders only bought $… | 174 | -5% | -2% | -6% | -2% | -9% | -16% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -35% | -27% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.61 (-14.8%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
