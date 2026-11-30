# Paper-trading scoreboard

Updated 2026-11-30 18:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $38.02 (-24.0%) = cash $38.02 + open coins $0.00 (started $50.00)
- Closed trades: 8 | wins 2 | open 0
- Profit: -$11.98 | average win +$4.44 | average loss -$3.48
- Profit without the single best trade: -$16.97
- How trades ended: stop loss 6, take profit 2

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |
| 11-30 04:55 | Peepleware | -$2.39 | stop loss (-51%) |
| 11-30 04:20 | Calloor | -$3.80 | stop loss (-82%) |
| 11-30 05:55 | NPC | +$3.88 | take profit (+102%) |
| 11-30 14:45 | fuck | -$4.35 | stop loss (-100%) |
| 11-30 17:05 | FN∞ | -$1.30 | stop loss (-54%) |

**Alert scorecard** (845 FOMO alerts logged, 8 bought; 24 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 731 | -23% | -34% | 24% | -33% | -23% |
| 6 hours | 590 | -42% | -73% | 17% | -67% | -41% |
| 24 hours | 105 | -52% | -81% | 14% | -97% | -51% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 342 | -18% | -29% | 25% |
| 1 hour | Not trending | 386 | -28% | -42% | 23% |
| 1 hour | Graduated | 644 | -16% | -27% | 27% |
| 1 hour | Still bonding | 86 | -74% | -100% | 5% |
| 6 hours | Trending | 278 | -45% | -75% | 15% |
| 6 hours | Not trending | 308 | -39% | -72% | 19% |
| 6 hours | Graduated | 526 | -39% | -64% | 19% |
| 6 hours | Still bonding | 63 | -66% | -100% | 5% |
| 24 hours | Trending | 39 | -56% | -77% | 8% |
| 24 hours | Not trending | 63 | -49% | -81% | 19% |
| 24 hours | Graduated | 91 | -52% | -80% | 14% |
| 24 hours | Still bonding | 14 | -58% | -100% | 14% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 188 | +7% | -25% | 24% |
| 1 hour | Not copycat | 543 | -33% | -40% | 24% |
| 6 hours | Copycat | 135 | -18% | -74% | 18% |
| 6 hours | Not copycat | 455 | -49% | -72% | 17% |
| 24 hours | Copycat | 27 | -33% | -81% | 15% |
| 24 hours | Not copycat | 78 | -59% | -83% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 393 | -23% | -27% | -51% | -70% | -62% | -82% |
| skip: top traders already selling | 142 | -53% | -63% | -65% | -81% | -77% | -90% |
| skip: only … top traders still holding | 131 | +15% | -70% | +8% | -83% | +25% | -81% |
| skip: coin is … min old | 68 | -16% | -6% | -23% | -24% | -40% | -62% |
| skip: liquidity only $… | 46 | -77% | -100% | -90% | -100% | -74% | -95% |
| skip: top traders only bought $… | 30 | -22% | -3% | +40% | -10% | -59% | -59% |
| skip: market cap $… outside range | 23 | +16% | +17% | +20% | +8% | +160% | +160% |
| skip: no DEX Screener price yet | 18 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |

## Coinbase trend rules

- Not started yet.
