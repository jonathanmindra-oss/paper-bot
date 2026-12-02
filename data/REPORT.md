# Paper-trading scoreboard

Updated 2026-12-02 23:10 UTC. Fake money only.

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

**Alert scorecard** (1355 FOMO alerts logged, 14 bought; 506 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1173 | -19% | -26% | 28% | -29% | -18% |
| 6 hours | 1011 | -33% | -61% | 20% | -84% | -33% |
| 24 hours | 786 | -50% | -76% | 14% | -59% | -50% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 22 alerts with no trending tag, 19 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 548 | -13% | -15% | 30% |
| 1 hour | Not trending | 605 | -24% | -41% | 25% |
| 1 hour | Graduated | 980 | -12% | -16% | 30% |
| 1 hour | Still bonding | 176 | -53% | -100% | 11% |
| 6 hours | Trending | 459 | -22% | -50% | 22% |
| 6 hours | Not trending | 550 | -42% | -70% | 19% |
| 6 hours | Graduated | 855 | -27% | -51% | 23% |
| 6 hours | Still bonding | 155 | -67% | -100% | 6% |
| 24 hours | Trending | 311 | -42% | -64% | 17% |
| 24 hours | Not trending | 456 | -57% | -83% | 13% |
| 24 hours | Graduated | 640 | -45% | -69% | 16% |
| 24 hours | Still bonding | 130 | -80% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 283 | +5% | -22% | 31% |
| 1 hour | Not copycat | 890 | -26% | -29% | 27% |
| 6 hours | Copycat | 267 | -10% | -68% | 23% |
| 6 hours | Not copycat | 744 | -41% | -58% | 19% |
| 24 hours | Copycat | 204 | -54% | -82% | 13% |
| 24 hours | Not copycat | 582 | -49% | -73% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 506 | -15% | -15% | -25% | -32% | -43% | -61% |
| skip: top traders already selling | 380 | -33% | -47% | -37% | -77% | -70% | -87% |
| skip: only … top traders still holding | 306 | -4% | -53% | -27% | -72% | -43% | -82% |
| skip: coin is … min old | 204 | -8% | -9% | -21% | -27% | -44% | -56% |
| skip: liquidity only $… | 179 | -39% | -52% | -55% | -83% | -61% | -84% |
| skip: market cap $… outside range | 163 | -2% | +0% | -15% | -6% | -10% | -6% |
| skip: top traders only bought $… | 48 | -33% | -19% | -38% | -74% | -52% | -67% |
| skip: no DEX Screener price yet | 47 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 5 | -2% | +0% | -68% | -68% | -46% | -40% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $49.67 (-0.7%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
