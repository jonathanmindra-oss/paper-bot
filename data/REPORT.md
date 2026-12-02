# Paper-trading scoreboard

Updated 2026-12-02 18:15 UTC. Fake money only.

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

**Alert scorecard** (1182 FOMO alerts logged, 12 bought; 471 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1039 | -19% | -27% | 27% | -39% | -18% |
| 6 hours | 945 | -33% | -62% | 20% | -84% | -33% |
| 24 hours | 676 | -56% | -82% | 12% | -53% | -56% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 22 alerts with no trending tag, 19 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 470 | -13% | -16% | 29% |
| 1 hour | Not trending | 549 | -24% | -38% | 24% |
| 1 hour | Graduated | 864 | -13% | -17% | 29% |
| 1 hour | Still bonding | 158 | -51% | -100% | 11% |
| 6 hours | Trending | 425 | -22% | -51% | 22% |
| 6 hours | Not trending | 518 | -43% | -72% | 18% |
| 6 hours | Graduated | 799 | -27% | -52% | 22% |
| 6 hours | Still bonding | 145 | -66% | -100% | 7% |
| 24 hours | Trending | 252 | -47% | -73% | 17% |
| 24 hours | Not trending | 405 | -62% | -87% | 10% |
| 24 hours | Graduated | 534 | -50% | -77% | 14% |
| 24 hours | Still bonding | 126 | -81% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 267 | +2% | -23% | 30% |
| 1 hour | Not copycat | 772 | -26% | -31% | 26% |
| 6 hours | Copycat | 250 | -10% | -69% | 22% |
| 6 hours | Not copycat | 695 | -42% | -58% | 19% |
| 24 hours | Copycat | 177 | -58% | -86% | 11% |
| 24 hours | Not copycat | 499 | -55% | -80% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 471 | -14% | -15% | -27% | -38% | -43% | -61% |
| skip: top traders already selling | 341 | -31% | -44% | -38% | -77% | -78% | -88% |
| skip: only … top traders still holding | 283 | -2% | -54% | -25% | -73% | -43% | -84% |
| skip: coin is … min old | 156 | -8% | -8% | -25% | -31% | -43% | -56% |
| skip: liquidity only $… | 147 | -45% | -50% | -53% | -83% | -62% | -86% |
| skip: market cap $… outside range | 139 | -2% | -0% | -16% | -5% | -18% | -5% |
| skip: top traders only bought $… | 46 | -29% | -17% | -37% | -74% | -53% | -74% |
| skip: no DEX Screener price yet | 45 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 4 | -2% | +0% | -68% | -68% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.16 (+0.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
