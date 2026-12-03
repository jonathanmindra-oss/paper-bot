# Paper-trading scoreboard

Updated 2026-12-03 03:10 UTC. Fake money only.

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

**Alert scorecard** (1460 FOMO alerts logged, 14 bought; 537 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1296 | -17% | -26% | 28% | -31% | -17% |
| 6 hours | 1104 | -33% | -58% | 21% | -84% | -33% |
| 24 hours | 875 | -49% | -77% | 15% | -62% | -49% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 22 alerts with no trending tag, 19 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 629 | -13% | -16% | 30% |
| 1 hour | Not trending | 647 | -21% | -37% | 25% |
| 1 hour | Graduated | 1099 | -11% | -17% | 30% |
| 1 hour | Still bonding | 180 | -53% | -100% | 12% |
| 6 hours | Trending | 516 | -22% | -46% | 23% |
| 6 hours | Not trending | 586 | -42% | -70% | 20% |
| 6 hours | Graduated | 932 | -26% | -47% | 24% |
| 6 hours | Still bonding | 171 | -69% | -100% | 7% |
| 24 hours | Trending | 367 | -40% | -66% | 18% |
| 24 hours | Not trending | 489 | -57% | -83% | 12% |
| 24 hours | Graduated | 718 | -44% | -71% | 16% |
| 24 hours | Still bonding | 141 | -80% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 311 | +1% | -25% | 29% |
| 1 hour | Not copycat | 985 | -23% | -27% | 27% |
| 6 hours | Copycat | 274 | -10% | -66% | 23% |
| 6 hours | Not copycat | 830 | -40% | -55% | 21% |
| 24 hours | Copycat | 245 | -49% | -83% | 16% |
| 24 hours | Not copycat | 630 | -50% | -73% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 537 | -14% | -14% | -24% | -33% | -42% | -61% |
| skip: top traders already selling | 412 | -28% | -47% | -39% | -77% | -64% | -88% |
| skip: only … top traders still holding | 319 | -2% | -50% | -28% | -69% | -46% | -82% |
| skip: coin is … min old | 221 | -11% | -9% | -22% | -27% | -42% | -55% |
| skip: liquidity only $… | 206 | -36% | -42% | -56% | -82% | -61% | -84% |
| skip: market cap $… outside range | 172 | -2% | +0% | -10% | -1% | -10% | -6% |
| skip: no DEX Screener price yet | 52 | - | - | - | - | - | - |
| skip: top traders only bought $… | 50 | -31% | -17% | -45% | -100% | -52% | -67% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 5 | -12% | -1% | -68% | -68% | -46% | -40% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.85 (-0.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
