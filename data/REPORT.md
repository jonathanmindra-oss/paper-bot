# Paper-trading scoreboard

Updated 2026-12-02 15:30 UTC. Fake money only.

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

**Alert scorecard** (1128 FOMO alerts logged, 12 bought; 450 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1000 | -18% | -27% | 26% | -39% | -18% |
| 6 hours | 901 | -34% | -64% | 19% | -84% | -33% |
| 24 hours | 623 | -57% | -83% | 11% | -53% | -57% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 22 alerts with no trending tag, 19 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 451 | -13% | -16% | 29% |
| 1 hour | Not trending | 529 | -23% | -37% | 24% |
| 1 hour | Graduated | 832 | -13% | -17% | 29% |
| 1 hour | Still bonding | 151 | -50% | -100% | 11% |
| 6 hours | Trending | 396 | -22% | -52% | 21% |
| 6 hours | Not trending | 503 | -43% | -71% | 18% |
| 6 hours | Graduated | 760 | -28% | -53% | 22% |
| 6 hours | Still bonding | 140 | -64% | -100% | 7% |
| 24 hours | Trending | 220 | -47% | -72% | 15% |
| 24 hours | Not trending | 384 | -63% | -87% | 9% |
| 24 hours | Graduated | 486 | -51% | -77% | 12% |
| 24 hours | Still bonding | 121 | -81% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 260 | +4% | -22% | 30% |
| 1 hour | Not copycat | 740 | -26% | -30% | 25% |
| 6 hours | Copycat | 247 | -11% | -69% | 21% |
| 6 hours | Not copycat | 654 | -42% | -59% | 19% |
| 24 hours | Copycat | 157 | -56% | -85% | 11% |
| 24 hours | Not copycat | 466 | -57% | -81% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 450 | -15% | -16% | -28% | -40% | -43% | -63% |
| skip: top traders already selling | 331 | -32% | -45% | -40% | -78% | -77% | -88% |
| skip: only … top traders still holding | 266 | -1% | -54% | -23% | -74% | -41% | -84% |
| skip: coin is … min old | 151 | -8% | -8% | -28% | -33% | -48% | -59% |
| skip: liquidity only $… | 141 | -44% | -49% | -53% | -82% | -62% | -83% |
| skip: market cap $… outside range | 129 | -2% | -0% | -15% | -5% | -28% | -10% |
| skip: no DEX Screener price yet | 45 | - | - | - | - | - | - |
| skip: top traders only bought $… | 40 | -23% | -3% | -39% | -94% | -57% | -78% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 4 | -2% | +0% | -68% | -68% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.16 (+0.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
