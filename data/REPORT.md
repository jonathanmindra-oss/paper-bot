# Paper-trading scoreboard

Updated 2026-12-02 13:00 UTC. Fake money only.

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

**Alert scorecard** (1089 FOMO alerts logged, 12 bought; 437 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 963 | -18% | -27% | 27% | -39% | -18% |
| 6 hours | 880 | -33% | -62% | 19% | -84% | -33% |
| 24 hours | 567 | -59% | -85% | 10% | -53% | -59% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 22 alerts with no trending tag, 19 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 430 | -12% | -15% | 30% |
| 1 hour | Not trending | 513 | -23% | -41% | 23% |
| 1 hour | Graduated | 799 | -12% | -17% | 29% |
| 1 hour | Still bonding | 147 | -49% | -100% | 11% |
| 6 hours | Trending | 383 | -22% | -51% | 21% |
| 6 hours | Not trending | 495 | -42% | -70% | 18% |
| 6 hours | Graduated | 742 | -28% | -52% | 22% |
| 6 hours | Still bonding | 137 | -64% | -100% | 7% |
| 24 hours | Trending | 189 | -51% | -78% | 13% |
| 24 hours | Not trending | 359 | -64% | -89% | 9% |
| 24 hours | Graduated | 431 | -54% | -80% | 11% |
| 24 hours | Still bonding | 120 | -81% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 249 | +4% | -23% | 29% |
| 1 hour | Not copycat | 714 | -26% | -31% | 26% |
| 6 hours | Copycat | 244 | -10% | -69% | 22% |
| 6 hours | Not copycat | 636 | -42% | -58% | 19% |
| 24 hours | Copycat | 149 | -57% | -85% | 11% |
| 24 hours | Not copycat | 418 | -60% | -86% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 437 | -16% | -16% | -31% | -41% | -42% | -67% |
| skip: top traders already selling | 321 | -33% | -47% | -39% | -77% | -77% | -88% |
| skip: only … top traders still holding | 255 | +1% | -54% | -22% | -73% | -40% | -87% |
| skip: coin is … min old | 147 | -8% | -9% | -32% | -33% | -51% | -60% |
| skip: liquidity only $… | 136 | -43% | -49% | -52% | -79% | -65% | -88% |
| skip: market cap $… outside range | 121 | -1% | +0% | -13% | -3% | -47% | -99% |
| skip: no DEX Screener price yet | 45 | - | - | - | - | - | - |
| skip: top traders only bought $… | 39 | -24% | -10% | -39% | -94% | -57% | -78% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 4 | -2% | +0% | -68% | -68% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.48 (+1.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
