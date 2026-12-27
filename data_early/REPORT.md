# Paper-trading scoreboard

Updated 2026-12-27 06:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $1.67 (-98.3%) = cash $1.67 + open coins $0.00 (started $100.00)
- Closed trades: 337 | wins 85 | open 0
- Profit: -$98.33 | average win +$3.81 | average loss -$1.67
- Profit without the single best trade: -$110.97
- How trades ended: stop loss 250, take profit 83, time limit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 22:45 | Anikura | -$0.90 | stop loss (-44%) |
| 12-22 23:30 | LUG | -$0.98 | stop loss (-48%) |
| 12-23 18:50 | Harvo | +$2.87 | take profit (+149%) |
| 12-23 19:15 | boids | +$3.00 | take profit (+155%) |
| 12-23 22:45 | KoBpfB6P | -$1.34 | stop loss (-66%) |
| 12-23 23:35 | 6EPwAh9r | -$0.84 | stop loss (-41%) |
| 12-23 23:35 | G95tVtDY | -$1.19 | stop loss (-59%) |
| 12-23 23:40 | bobbles | -$0.94 | stop loss (-46%) |
| 12-24 01:15 | ELLIGATOR | -$1.47 | stop loss (-73%) |
| 12-24 02:25 | PELICAN | -$1.35 | stop loss (-67%) |

**Alert scorecard** (20764 FOMO alerts logged, 337 bought; 8042 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 18822 | -23% | -31% | 25% | +2% | -23% |
| 6 hours | 18692 | -11% | -57% | 18% | -18% | -10% |
| 24 hours | 17942 | +167% | -73% | 15% | -20% | +171% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 7433 | -12% | -19% | 29% |
| 1 hour | Not trending | 11366 | -30% | -43% | 23% |
| 1 hour | Graduated | 14713 | -12% | -18% | 30% |
| 1 hour | Still bonding | 4105 | -61% | -100% | 10% |
| 6 hours | Trending | 7385 | -29% | -44% | 20% |
| 6 hours | Not trending | 11284 | +2% | -66% | 17% |
| 6 hours | Graduated | 14619 | +6% | -42% | 21% |
| 6 hours | Still bonding | 4069 | -70% | -100% | 7% |
| 24 hours | Trending | 7126 | -25% | -65% | 17% |
| 24 hours | Not trending | 10793 | +294% | -78% | 13% |
| 24 hours | Graduated | 14053 | +11% | -62% | 17% |
| 24 hours | Still bonding | 3885 | +732% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 5857 | -12% | -20% | 29% |
| 1 hour | Not copycat | 12965 | -27% | -37% | 23% |
| 6 hours | Copycat | 5819 | -27% | -46% | 20% |
| 6 hours | Not copycat | 12873 | -3% | -63% | 17% |
| 24 hours | Copycat | 5640 | -35% | -69% | 12% |
| 24 hours | Not copycat | 12302 | +260% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 8042 | -17% | -28% | +188% | -58% | -38% | -76% |
| skip: only … top traders still holding | 6143 | -40% | -60% | -52% | -78% | -51% | -85% |
| skip: top traders already selling | 6045 | -19% | -41% | -40% | -70% | +542% | -82% |
| skip: coin is … min old | 3658 | -4% | -9% | -14% | -24% | -25% | -47% |
| skip: market cap $… outside range | 1613 | -6% | -2% | +290% | -10% | +292% | -25% |
| skip: liquidity only $… | 1206 | -54% | -100% | -61% | -100% | +25% | -100% |
| skip: no DEX Screener price yet | 732 | - | - | - | - | - | - |
| skip: top traders only bought $… | 685 | -23% | -8% | -23% | -18% | -33% | -45% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: bet $… is under the $… minimum buy | 115 | -14% | -61% | -48% | -84% | -45% | -92% |
| skip: already up …% since the alert | 37 | -3% | -38% | -42% | -71% | -72% | -91% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: coin launch time unknown | 15 | -25% | -30% | -42% | -33% | -56% | -43% |
| skip: big-name copycat (…) | 10 | -50% | -69% | -91% | -92% | -89% | -96% |

## Coinbase trend rules

- Not started yet.
