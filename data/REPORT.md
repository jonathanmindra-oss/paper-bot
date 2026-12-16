# Paper-trading scoreboard

Updated 2026-12-16 02:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $65.75 (-34.2%) = cash $45.90 + open coins $19.85 (started $100.00)
- Closed trades: 17 | wins 2 | open 3
- Profit: -$33.44 | average win +$16.61 | average loss -$4.44
- Profit without the single best trade: -$57.89
- How trades ended: stop loss 14, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $7.00 | +37% |
| ODALL | 12-15 21:10 | $7.00 | -16% |
| MIMI | 12-16 02:15 | $6.66 | -33% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |

**Alert scorecard** (4436 FOMO alerts logged, 20 bought; 2513 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3977 | -15% | -14% | 30% | -26% | -15% |
| 6 hours | 3846 | -27% | -34% | 23% | -51% | -27% |
| 24 hours | 3665 | -33% | -58% | 17% | -71% | -33% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1751 | -8% | -13% | 30% |
| 1 hour | Not trending | 2221 | -21% | -16% | 30% |
| 1 hour | Graduated | 3421 | -9% | -10% | 33% |
| 1 hour | Still bonding | 552 | -56% | -100% | 15% |
| 6 hours | Trending | 1675 | -22% | -31% | 24% |
| 6 hours | Not trending | 2166 | -32% | -38% | 23% |
| 6 hours | Graduated | 3296 | -22% | -29% | 26% |
| 6 hours | Still bonding | 546 | -62% | -100% | 10% |
| 24 hours | Trending | 1582 | -29% | -54% | 18% |
| 24 hours | Not trending | 2078 | -36% | -61% | 17% |
| 24 hours | Graduated | 3135 | -29% | -52% | 19% |
| 24 hours | Still bonding | 526 | -59% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 964 | +2% | -10% | 36% |
| 1 hour | Not copycat | 3013 | -21% | -16% | 29% |
| 6 hours | Copycat | 900 | -14% | -29% | 25% |
| 6 hours | Not copycat | 2946 | -31% | -37% | 23% |
| 24 hours | Copycat | 866 | -32% | -56% | 13% |
| 24 hours | Not copycat | 2799 | -33% | -59% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2513 | -10% | -12% | -23% | -33% | -39% | -61% |
| skip: top traders already selling | 1087 | -14% | -28% | -34% | -57% | -48% | -75% |
| skip: only … top traders still holding | 919 | -33% | -41% | -41% | -67% | -42% | -79% |
| skip: coin is … min old | 734 | -2% | -7% | -9% | -19% | -16% | -45% |
| skip: liquidity only $… | 680 | -22% | -37% | -43% | -61% | -39% | -73% |
| skip: market cap $… outside range | 590 | -2% | -1% | -5% | -2% | -10% | -10% |
| skip: no DEX Screener price yet | 233 | - | - | - | - | - | - |
| skip: top traders only bought $… | 154 | -5% | -2% | -3% | -1% | -13% | -13% |
| skip: already holding it | 13 | -17% | -14% | -55% | -71% | -71% | -87% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $39.28 (-21.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
