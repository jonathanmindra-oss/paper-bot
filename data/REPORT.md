# Paper-trading scoreboard

Updated 2026-12-16 05:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $61.77 (-38.2%) = cash $46.44 + open coins $15.33 (started $100.00)
- Closed trades: 18 | wins 2 | open 2
- Profit: -$39.56 | average win +$16.61 | average loss -$4.55
- Profit without the single best trade: -$64.01
- How trades ended: stop loss 15, take profit 2, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $7.00 | +38% |
| ODALL | 12-15 21:10 | $7.00 | -18% |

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

**Alert scorecard** (4533 FOMO alerts logged, 20 bought; 2530 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4040 | -14% | -14% | 30% | -29% | -14% |
| 6 hours | 3955 | -28% | -34% | 24% | -49% | -28% |
| 24 hours | 3677 | -33% | -58% | 17% | -71% | -33% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 5 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1778 | -8% | -13% | 30% |
| 1 hour | Not trending | 2257 | -19% | -15% | 30% |
| 1 hour | Graduated | 3478 | -7% | -10% | 33% |
| 1 hour | Still bonding | 558 | -56% | -100% | 15% |
| 6 hours | Trending | 1740 | -23% | -31% | 24% |
| 6 hours | Not trending | 2210 | -32% | -38% | 23% |
| 6 hours | Graduated | 3400 | -22% | -29% | 26% |
| 6 hours | Still bonding | 551 | -62% | -100% | 11% |
| 24 hours | Trending | 1586 | -29% | -54% | 18% |
| 24 hours | Not trending | 2086 | -36% | -61% | 17% |
| 24 hours | Graduated | 3144 | -28% | -52% | 19% |
| 24 hours | Still bonding | 529 | -60% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1000 | +3% | -9% | 36% |
| 1 hour | Not copycat | 3040 | -20% | -16% | 29% |
| 6 hours | Copycat | 949 | -14% | -28% | 26% |
| 6 hours | Not copycat | 3006 | -32% | -37% | 23% |
| 24 hours | Copycat | 866 | -32% | -56% | 13% |
| 24 hours | Not copycat | 2811 | -33% | -59% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2530 | -10% | -12% | -23% | -32% | -39% | -60% |
| skip: top traders already selling | 1113 | -10% | -28% | -35% | -57% | -48% | -75% |
| skip: only … top traders still holding | 935 | -33% | -43% | -42% | -67% | -42% | -78% |
| skip: coin is … min old | 752 | -3% | -7% | -9% | -19% | -16% | -45% |
| skip: liquidity only $… | 686 | -22% | -37% | -43% | -62% | -39% | -74% |
| skip: market cap $… outside range | 619 | -2% | -1% | -5% | -2% | -10% | -10% |
| skip: no DEX Screener price yet | 235 | - | - | - | - | - | - |
| skip: top traders only bought $… | 154 | -5% | -2% | -4% | -1% | -13% | -13% |
| skip: already holding it | 13 | -17% | -14% | -32% | -31% | -71% | -87% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $39.69 (-20.6%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
