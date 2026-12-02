# Paper-trading scoreboard

Updated 2026-12-02 21:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $26.85 (-46.3%) = cash $26.85 + open coins $0.00 (started $50.00)
- Closed trades: 12 | wins 1 | open 0
- Profit: -$23.15 | average win +$5.09 | average loss -$2.57
- Profit without the single best trade: -$28.24
- How trades ended: stop loss 10, take profit 1, time limit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |
| 12-01 20:05 | charity | -$2.11 | stop loss (-63%) |
| 12-01 20:50 | DRAFT | -$1.49 | stop loss (-47%) |
| 12-01 23:05 | DELULU | -$1.36 | stop loss (-45%) |
| 12-01 23:35 | Warren | -$1.27 | stop loss (-44%) |

**Alert scorecard** (1263 FOMO alerts logged, 12 bought; 489 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1094 | -19% | -26% | 28% | -39% | -19% |
| 6 hours | 980 | -33% | -61% | 20% | -84% | -33% |
| 24 hours | 749 | -52% | -78% | 13% | -60% | -52% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 22 alerts with no trending tag, 19 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 502 | -13% | -15% | 30% |
| 1 hour | Not trending | 572 | -24% | -39% | 25% |
| 1 hour | Graduated | 908 | -12% | -15% | 31% |
| 1 hour | Still bonding | 169 | -54% | -100% | 11% |
| 6 hours | Trending | 446 | -23% | -51% | 21% |
| 6 hours | Not trending | 532 | -42% | -70% | 19% |
| 6 hours | Graduated | 829 | -27% | -52% | 22% |
| 6 hours | Still bonding | 150 | -67% | -100% | 7% |
| 24 hours | Trending | 297 | -42% | -64% | 16% |
| 24 hours | Not trending | 433 | -60% | -85% | 11% |
| 24 hours | Graduated | 605 | -47% | -71% | 14% |
| 24 hours | Still bonding | 128 | -80% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 273 | +2% | -21% | 31% |
| 1 hour | Not copycat | 821 | -26% | -30% | 27% |
| 6 hours | Copycat | 261 | -9% | -68% | 23% |
| 6 hours | Not copycat | 719 | -42% | -58% | 19% |
| 24 hours | Copycat | 198 | -55% | -83% | 12% |
| 24 hours | Not copycat | 551 | -51% | -75% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 489 | -15% | -15% | -25% | -36% | -42% | -61% |
| skip: top traders already selling | 351 | -32% | -46% | -39% | -77% | -73% | -88% |
| skip: only … top traders still holding | 294 | -3% | -53% | -27% | -71% | -43% | -83% |
| skip: coin is … min old | 176 | -6% | -7% | -21% | -27% | -44% | -56% |
| skip: liquidity only $… | 162 | -45% | -51% | -55% | -83% | -61% | -84% |
| skip: market cap $… outside range | 161 | -2% | +0% | -16% | -6% | -14% | -8% |
| skip: no DEX Screener price yet | 47 | - | - | - | - | - | - |
| skip: top traders only bought $… | 47 | -33% | -19% | -36% | -54% | -52% | -67% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 4 | -2% | +0% | -68% | -68% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.25 (+0.5%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
