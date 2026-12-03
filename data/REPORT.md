# Paper-trading scoreboard

Updated 2026-12-03 00:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $30.06 (-39.9%) = cash $30.06 + open coins $0.00 (started $50.00)
- Closed trades: 14 | wins 2 | open 0
- Profit: -$19.94 | average win +$4.84 | average loss -$2.47
- Profit without the single best trade: -$25.03
- How trades ended: stop loss 11, take profit 2, time limit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |
| 12-01 20:05 | charity | -$2.11 | stop loss (-63%) |
| 12-01 20:50 | DRAFT | -$1.49 | stop loss (-47%) |
| 12-01 23:05 | DELULU | -$1.36 | stop loss (-45%) |
| 12-01 23:35 | Warren | -$1.27 | stop loss (-44%) |
| 12-02 21:50 | Soratan | +$4.60 | take profit (+177%) |
| 12-02 23:05 | AGI | -$1.39 | stop loss (-43%) |

**Alert scorecard** (1393 FOMO alerts logged, 14 bought; 529 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1242 | -18% | -27% | 27% | -31% | -18% |
| 6 hours | 1039 | -33% | -59% | 20% | -84% | -33% |
| 24 hours | 837 | -50% | -77% | 14% | -62% | -49% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 22 alerts with no trending tag, 19 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 588 | -14% | -16% | 29% |
| 1 hour | Not trending | 634 | -21% | -38% | 25% |
| 1 hour | Graduated | 1047 | -12% | -17% | 30% |
| 1 hour | Still bonding | 178 | -54% | -100% | 11% |
| 6 hours | Trending | 474 | -23% | -49% | 22% |
| 6 hours | Not trending | 563 | -42% | -69% | 19% |
| 6 hours | Graduated | 881 | -27% | -49% | 23% |
| 6 hours | Still bonding | 157 | -68% | -100% | 6% |
| 24 hours | Trending | 348 | -41% | -67% | 18% |
| 24 hours | Not trending | 470 | -57% | -83% | 12% |
| 24 hours | Graduated | 691 | -44% | -71% | 16% |
| 24 hours | Still bonding | 130 | -80% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 300 | +2% | -25% | 29% |
| 1 hour | Not copycat | 942 | -24% | -28% | 27% |
| 6 hours | Copycat | 269 | -10% | -68% | 23% |
| 6 hours | Not copycat | 770 | -41% | -57% | 19% |
| 24 hours | Copycat | 234 | -50% | -84% | 15% |
| 24 hours | Not copycat | 603 | -49% | -73% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 529 | -15% | -15% | -25% | -31% | -42% | -63% |
| skip: top traders already selling | 393 | -29% | -47% | -37% | -77% | -65% | -88% |
| skip: only … top traders still holding | 312 | -4% | -51% | -28% | -72% | -44% | -82% |
| skip: coin is … min old | 207 | -10% | -9% | -21% | -26% | -43% | -56% |
| skip: liquidity only $… | 187 | -38% | -49% | -55% | -83% | -61% | -85% |
| skip: market cap $… outside range | 167 | -2% | +0% | -14% | -6% | -10% | -6% |
| skip: no DEX Screener price yet | 50 | - | - | - | - | - | - |
| skip: top traders only bought $… | 49 | -32% | -17% | -45% | -100% | -52% | -67% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 5 | -12% | -1% | -68% | -68% | -46% | -40% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.69 (-0.6%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
