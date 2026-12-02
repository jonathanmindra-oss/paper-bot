# Paper-trading scoreboard

Updated 2026-12-02 00:35 UTC. Fake money only.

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

**Alert scorecard** (905 FOMO alerts logged, 12 bought; 385 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 780 | -20% | -27% | 26% | -39% | -20% |
| 6 hours | 646 | -41% | -69% | 18% | -87% | -41% |
| 24 hours | 485 | -56% | -84% | 11% | -53% | -56% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 317 | -15% | -19% | 27% |
| 1 hour | Not trending | 444 | -24% | -36% | 24% |
| 1 hour | Graduated | 639 | -12% | -15% | 28% |
| 1 hour | Still bonding | 125 | -63% | -100% | 10% |
| 6 hours | Trending | 253 | -36% | -57% | 21% |
| 6 hours | Not trending | 392 | -45% | -78% | 17% |
| 6 hours | Graduated | 528 | -35% | -59% | 21% |
| 6 hours | Still bonding | 118 | -68% | -100% | 6% |
| 24 hours | Trending | 156 | -45% | -75% | 15% |
| 24 hours | Not trending | 310 | -62% | -88% | 9% |
| 24 hours | Graduated | 362 | -49% | -79% | 13% |
| 24 hours | Still bonding | 107 | -80% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 201 | +10% | -20% | 29% |
| 1 hour | Not copycat | 579 | -31% | -31% | 24% |
| 6 hours | Copycat | 175 | -27% | -76% | 19% |
| 6 hours | Not copycat | 471 | -46% | -67% | 18% |
| 24 hours | Copycat | 137 | -54% | -85% | 12% |
| 24 hours | Not copycat | 348 | -56% | -83% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 385 | -19% | -17% | -33% | -37% | -38% | -54% |
| skip: top traders already selling | 271 | -35% | -46% | -64% | -78% | -76% | -87% |
| skip: only … top traders still holding | 197 | +0% | -56% | -15% | -78% | -33% | -84% |
| skip: coin is … min old | 127 | -10% | -8% | -33% | -33% | -42% | -53% |
| skip: liquidity only $… | 114 | -50% | -50% | -53% | -79% | -63% | -87% |
| skip: market cap $… outside range | 98 | -1% | +0% | -24% | -4% | -50% | -100% |
| skip: top traders only bought $… | 37 | -25% | -17% | -38% | -97% | -57% | -95% |
| skip: no DEX Screener price yet | 36 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: already holding it | 4 | -2% | +0% | -89% | -89% | -40% | -16% |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | -100% | -100% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.27 (+0.5%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
