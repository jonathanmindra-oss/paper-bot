# Paper-trading scoreboard

Updated 2026-12-03 05:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $28.63 (-42.7%) = cash $28.63 + open coins $0.00 (started $50.00)
- Closed trades: 15 | wins 2 | open 0
- Profit: -$21.37 | average win +$4.84 | average loss -$2.39
- Profit without the single best trade: -$26.46
- How trades ended: stop loss 12, take profit 2, time limit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |
| 12-01 20:05 | charity | -$2.11 | stop loss (-63%) |
| 12-01 20:50 | DRAFT | -$1.49 | stop loss (-47%) |
| 12-01 23:05 | DELULU | -$1.36 | stop loss (-45%) |
| 12-01 23:35 | Warren | -$1.27 | stop loss (-44%) |
| 12-02 21:50 | Soratan | +$4.60 | take profit (+177%) |
| 12-02 23:05 | AGI | -$1.39 | stop loss (-43%) |
| 12-03 04:15 | PQC | -$1.43 | stop loss (-47%) |

**Alert scorecard** (1497 FOMO alerts logged, 15 bought; 560 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1338 | -18% | -27% | 27% | -35% | -18% |
| 6 hours | 1194 | -32% | -58% | 22% | -81% | -32% |
| 24 hours | 903 | -50% | -77% | 14% | -62% | -50% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 22 alerts with no trending tag, 19 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 653 | -15% | -19% | 29% |
| 1 hour | Not trending | 665 | -22% | -37% | 25% |
| 1 hour | Graduated | 1138 | -12% | -19% | 30% |
| 1 hour | Still bonding | 183 | -54% | -100% | 11% |
| 6 hours | Trending | 568 | -22% | -46% | 23% |
| 6 hours | Not trending | 624 | -41% | -69% | 21% |
| 6 hours | Graduated | 1018 | -26% | -47% | 25% |
| 6 hours | Still bonding | 175 | -69% | -100% | 7% |
| 24 hours | Trending | 386 | -41% | -67% | 18% |
| 24 hours | Not trending | 498 | -57% | -83% | 12% |
| 24 hours | Graduated | 746 | -44% | -71% | 16% |
| 24 hours | Still bonding | 141 | -80% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 326 | -2% | -26% | 28% |
| 1 hour | Not copycat | 1012 | -23% | -27% | 27% |
| 6 hours | Copycat | 293 | -14% | -68% | 22% |
| 6 hours | Not copycat | 901 | -38% | -54% | 22% |
| 24 hours | Copycat | 251 | -49% | -82% | 16% |
| 24 hours | Not copycat | 652 | -50% | -73% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 560 | -14% | -14% | -21% | -32% | -43% | -64% |
| skip: top traders already selling | 421 | -30% | -49% | -37% | -77% | -64% | -88% |
| skip: only … top traders still holding | 327 | -3% | -51% | -28% | -68% | -46% | -82% |
| skip: coin is … min old | 230 | -11% | -9% | -20% | -24% | -43% | -56% |
| skip: liquidity only $… | 213 | -37% | -42% | -55% | -79% | -62% | -84% |
| skip: market cap $… outside range | 173 | -1% | +0% | -10% | -1% | -11% | -8% |
| skip: no DEX Screener price yet | 53 | - | - | - | - | - | - |
| skip: top traders only bought $… | 50 | -31% | -17% | -45% | -100% | -52% | -67% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 6 | -24% | -28% | -70% | -73% | -46% | -40% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.39 (-1.2%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
