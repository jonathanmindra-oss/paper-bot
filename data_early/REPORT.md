# Paper-trading scoreboard

Updated 2026-12-28 01:55 UTC. Fake money only.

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

**Alert scorecard** (21379 FOMO alerts logged, 337 bought; 8215 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 19377 | -23% | -31% | 25% | +2% | -24% |
| 6 hours | 19207 | -11% | -57% | 18% | -18% | -11% |
| 24 hours | 18741 | +158% | -74% | 14% | -20% | +161% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 28 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 7651 | -12% | -19% | 29% |
| 1 hour | Not trending | 11700 | -31% | -44% | 22% |
| 1 hour | Graduated | 15119 | -12% | -18% | 29% |
| 1 hour | Still bonding | 4254 | -62% | -100% | 9% |
| 6 hours | Trending | 7586 | -29% | -44% | 20% |
| 6 hours | Not trending | 11598 | +0% | -66% | 17% |
| 6 hours | Graduated | 14992 | +5% | -42% | 21% |
| 6 hours | Still bonding | 4211 | -70% | -100% | 7% |
| 24 hours | Trending | 7405 | -26% | -66% | 16% |
| 24 hours | Not trending | 11313 | +278% | -79% | 13% |
| 24 hours | Graduated | 14655 | +9% | -62% | 17% |
| 24 hours | Still bonding | 4082 | +693% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 5959 | -13% | -20% | 29% |
| 1 hour | Not copycat | 13418 | -28% | -38% | 23% |
| 6 hours | Copycat | 5927 | -27% | -46% | 21% |
| 6 hours | Not copycat | 13280 | -4% | -64% | 17% |
| 24 hours | Copycat | 5837 | -37% | -70% | 12% |
| 24 hours | Not copycat | 12904 | +245% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 8215 | -17% | -28% | +184% | -58% | -38% | -76% |
| skip: only … top traders still holding | 6408 | -40% | -61% | -51% | -78% | -52% | -85% |
| skip: top traders already selling | 6185 | -19% | -42% | -40% | -70% | +514% | -83% |
| skip: coin is … min old | 3726 | -4% | -9% | -14% | -24% | -25% | -47% |
| skip: market cap $… outside range | 1646 | -7% | -3% | +285% | -10% | +285% | -25% |
| skip: liquidity only $… | 1244 | -54% | -100% | -62% | -100% | +22% | -100% |
| skip: no DEX Screener price yet | 739 | - | - | - | - | - | - |
| skip: top traders only bought $… | 718 | -24% | -8% | -23% | -19% | -32% | -45% |
| skip: bet $… is under the $… minimum buy | 139 | -17% | -54% | -45% | -83% | -55% | -92% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: already up …% since the alert | 39 | -6% | -42% | -43% | -73% | -73% | -91% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: coin launch time unknown | 20 | -5% | -9% | +20% | +37% | -56% | -48% |
| skip: big-name copycat (…) | 10 | -50% | -69% | -91% | -92% | -89% | -96% |

## Coinbase trend rules

- Not started yet.
