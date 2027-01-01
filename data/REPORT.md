# Paper-trading scoreboard

Updated 2027-01-01 03:15 UTC. Fake money only.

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

**Alert scorecard** (9610 FOMO alerts logged, 27 bought; 5934 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8864 | -17% | -16% | 29% | -35% | -17% |
| 6 hours | 8802 | +25% | -38% | 22% | -57% | +26% |
| 24 hours | 8601 | +29% | -60% | 18% | -70% | +29% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 6 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3883 | -11% | -13% | 31% |
| 1 hour | Not trending | 4976 | -22% | -20% | 29% |
| 1 hour | Graduated | 7555 | -10% | -12% | 32% |
| 1 hour | Still bonding | 1305 | -58% | -100% | 14% |
| 6 hours | Trending | 3864 | -26% | -32% | 23% |
| 6 hours | Not trending | 4933 | +66% | -44% | 22% |
| 6 hours | Graduated | 7508 | +41% | -31% | 24% |
| 6 hours | Still bonding | 1290 | -66% | -100% | 11% |
| 24 hours | Trending | 3789 | -23% | -54% | 20% |
| 24 hours | Not trending | 4807 | +70% | -64% | 17% |
| 24 hours | Graduated | 7340 | +45% | -53% | 20% |
| 24 hours | Still bonding | 1257 | -65% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1661 | -4% | -10% | 34% |
| 1 hour | Not copycat | 7203 | -20% | -19% | 28% |
| 6 hours | Copycat | 1659 | -22% | -29% | 22% |
| 6 hours | Not copycat | 7143 | +36% | -41% | 22% |
| 24 hours | Copycat | 1639 | -36% | -59% | 12% |
| 24 hours | Not copycat | 6962 | +44% | -60% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5934 | -7% | -10% | -17% | -28% | -28% | -55% |
| skip: top traders already selling | 2340 | -15% | -30% | -39% | -61% | -48% | -78% |
| skip: only … top traders still holding | 2337 | -30% | -36% | -39% | -60% | -42% | -76% |
| skip: liquidity only $… | 1625 | -28% | -40% | -42% | -64% | +0% | -71% |
| skip: coin is … min old | 1559 | -2% | -6% | -11% | -17% | -19% | -41% |
| skip: market cap $… outside range | 1045 | -3% | -1% | +460% | -4% | +475% | -16% |
| skip: no DEX Screener price yet | 347 | - | - | - | - | - | - |
| skip: top traders only bought $… | 296 | -11% | -3% | -12% | -7% | -16% | -19% |
| skip: already holding it | 19 | -24% | -20% | -45% | -52% | -52% | -79% |
| skip: coin launch time unknown | 9 | +19% | +22% | +44% | +62% | +105% | +21% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $43.79 (-12.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
