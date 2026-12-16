# Paper-trading scoreboard

Updated 2026-12-16 13:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $63.41 (-36.6%) = cash $46.44 + open coins $16.97 (started $100.00)
- Closed trades: 18 | wins 2 | open 2
- Profit: -$39.56 | average win +$16.61 | average loss -$4.55
- Profit without the single best trade: -$64.01
- How trades ended: stop loss 15, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $7.00 | +24% |
| ODALL | 12-15 21:10 | $7.00 | +19% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |
| 12-14 16:25 | Bobcoin | -$3.12 | stop loss (-41%) |
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |

**Alert scorecard** (4642 FOMO alerts logged, 20 bought; 2594 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4182 | -14% | -14% | 30% | -29% | -14% |
| 6 hours | 4119 | -27% | -33% | 24% | -54% | -27% |
| 24 hours | 3710 | -33% | -57% | 17% | -71% | -33% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1840 | -9% | -12% | 30% |
| 1 hour | Not trending | 2337 | -18% | -15% | 30% |
| 1 hour | Graduated | 3607 | -7% | -10% | 33% |
| 1 hour | Still bonding | 571 | -57% | -100% | 15% |
| 6 hours | Trending | 1817 | -23% | -31% | 23% |
| 6 hours | Not trending | 2297 | -30% | -35% | 24% |
| 6 hours | Graduated | 3548 | -21% | -27% | 26% |
| 6 hours | Still bonding | 567 | -64% | -100% | 10% |
| 24 hours | Trending | 1607 | -28% | -54% | 18% |
| 24 hours | Not trending | 2098 | -36% | -61% | 17% |
| 24 hours | Graduated | 3174 | -28% | -52% | 19% |
| 24 hours | Still bonding | 532 | -60% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1056 | +2% | -8% | 36% |
| 1 hour | Not copycat | 3126 | -19% | -17% | 28% |
| 6 hours | Copycat | 1032 | -14% | -24% | 25% |
| 6 hours | Not copycat | 3087 | -31% | -38% | 23% |
| 24 hours | Copycat | 869 | -32% | -56% | 13% |
| 24 hours | Not copycat | 2841 | -33% | -58% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2594 | -10% | -12% | -21% | -32% | -39% | -60% |
| skip: top traders already selling | 1146 | -9% | -27% | -32% | -56% | -48% | -75% |
| skip: only … top traders still holding | 950 | -33% | -41% | -42% | -67% | -42% | -78% |
| skip: coin is … min old | 762 | -3% | -7% | -9% | -19% | -16% | -45% |
| skip: liquidity only $… | 704 | -23% | -37% | -42% | -61% | -39% | -74% |
| skip: market cap $… outside range | 652 | -2% | -1% | -5% | -3% | -10% | -10% |
| skip: no DEX Screener price yet | 235 | - | - | - | - | - | - |
| skip: top traders only bought $… | 154 | -5% | -2% | -4% | -1% | -13% | -13% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -71% | -87% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $38.96 (-22.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
