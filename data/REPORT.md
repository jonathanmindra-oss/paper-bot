# Paper-trading scoreboard

Updated 2026-12-02 20:40 UTC. Fake money only.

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

**Alert scorecard** (1238 FOMO alerts logged, 12 bought; 485 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1080 | -19% | -26% | 28% | -39% | -18% |
| 6 hours | 977 | -33% | -61% | 20% | -84% | -33% |
| 24 hours | 730 | -53% | -79% | 13% | -56% | -53% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 22 alerts with no trending tag, 19 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 494 | -13% | -15% | 30% |
| 1 hour | Not trending | 566 | -24% | -38% | 25% |
| 1 hour | Graduated | 899 | -12% | -15% | 30% |
| 1 hour | Still bonding | 164 | -52% | -100% | 11% |
| 6 hours | Trending | 445 | -23% | -51% | 21% |
| 6 hours | Not trending | 530 | -42% | -70% | 19% |
| 6 hours | Graduated | 827 | -27% | -52% | 22% |
| 6 hours | Still bonding | 149 | -66% | -100% | 7% |
| 24 hours | Trending | 287 | -43% | -65% | 16% |
| 24 hours | Not trending | 424 | -61% | -86% | 10% |
| 24 hours | Graduated | 586 | -47% | -72% | 14% |
| 24 hours | Still bonding | 128 | -80% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 270 | +2% | -22% | 30% |
| 1 hour | Not copycat | 810 | -26% | -30% | 27% |
| 6 hours | Copycat | 261 | -9% | -68% | 23% |
| 6 hours | Not copycat | 716 | -42% | -58% | 19% |
| 24 hours | Copycat | 195 | -56% | -83% | 12% |
| 24 hours | Not copycat | 535 | -52% | -75% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 485 | -15% | -15% | -26% | -36% | -43% | -61% |
| skip: top traders already selling | 349 | -31% | -45% | -39% | -77% | -74% | -88% |
| skip: only … top traders still holding | 292 | -3% | -54% | -27% | -72% | -43% | -83% |
| skip: coin is … min old | 173 | -7% | -7% | -21% | -27% | -44% | -56% |
| skip: liquidity only $… | 155 | -44% | -50% | -54% | -83% | -61% | -85% |
| skip: market cap $… outside range | 151 | -2% | +0% | -16% | -6% | -15% | -10% |
| skip: top traders only bought $… | 47 | -33% | -19% | -36% | -54% | -53% | -74% |
| skip: no DEX Screener price yet | 46 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 4 | -2% | +0% | -68% | -68% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.47 (+0.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
