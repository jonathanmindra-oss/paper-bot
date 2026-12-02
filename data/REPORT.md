# Paper-trading scoreboard

Updated 2026-12-02 21:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $31.45 (-37.1%) = cash $31.45 + open coins $0.00 (started $50.00)
- Closed trades: 13 | wins 2 | open 0
- Profit: -$18.55 | average win +$4.84 | average loss -$2.57
- Profit without the single best trade: -$23.64
- How trades ended: stop loss 10, take profit 2, time limit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |
| 11-30 14:45 | fuck | -$4.02 | stop loss (-100%) |
| 12-01 00:20 | 🟢 | -$2.14 | stop loss (-58%) |
| 12-01 20:05 | charity | -$2.11 | stop loss (-63%) |
| 12-01 20:50 | DRAFT | -$1.49 | stop loss (-47%) |
| 12-01 23:05 | DELULU | -$1.36 | stop loss (-45%) |
| 12-01 23:35 | Warren | -$1.27 | stop loss (-44%) |
| 12-02 21:50 | Soratan | +$4.60 | take profit (+177%) |

**Alert scorecard** (1289 FOMO alerts logged, 13 bought; 498 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1117 | -19% | -26% | 28% | -39% | -19% |
| 6 hours | 994 | -33% | -61% | 20% | -84% | -33% |
| 24 hours | 764 | -51% | -77% | 14% | -60% | -51% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 22 alerts with no trending tag, 19 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 519 | -13% | -15% | 31% |
| 1 hour | Not trending | 578 | -25% | -40% | 25% |
| 1 hour | Graduated | 927 | -12% | -15% | 31% |
| 1 hour | Still bonding | 173 | -54% | -100% | 11% |
| 6 hours | Trending | 450 | -23% | -51% | 22% |
| 6 hours | Not trending | 542 | -42% | -71% | 19% |
| 6 hours | Graduated | 840 | -27% | -51% | 23% |
| 6 hours | Still bonding | 153 | -67% | -100% | 7% |
| 24 hours | Trending | 301 | -42% | -64% | 17% |
| 24 hours | Not trending | 444 | -58% | -84% | 12% |
| 24 hours | Graduated | 620 | -46% | -71% | 15% |
| 24 hours | Still bonding | 128 | -80% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 273 | +2% | -21% | 31% |
| 1 hour | Not copycat | 844 | -26% | -28% | 27% |
| 6 hours | Copycat | 263 | -10% | -68% | 23% |
| 6 hours | Not copycat | 731 | -42% | -58% | 19% |
| 24 hours | Copycat | 203 | -55% | -82% | 13% |
| 24 hours | Not copycat | 561 | -50% | -74% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 498 | -16% | -15% | -25% | -35% | -43% | -61% |
| skip: top traders already selling | 361 | -32% | -46% | -39% | -77% | -71% | -87% |
| skip: only … top traders still holding | 296 | -3% | -52% | -27% | -72% | -43% | -82% |
| skip: coin is … min old | 183 | -7% | -8% | -21% | -27% | -44% | -56% |
| skip: liquidity only $… | 167 | -45% | -52% | -56% | -83% | -61% | -84% |
| skip: market cap $… outside range | 162 | -2% | +0% | -15% | -6% | -13% | -8% |
| skip: no DEX Screener price yet | 47 | - | - | - | - | - | - |
| skip: top traders only bought $… | 47 | -33% | -19% | -36% | -54% | -52% | -67% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 4 | -2% | +0% | -68% | -68% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.85 (-0.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
