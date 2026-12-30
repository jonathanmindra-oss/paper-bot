# Paper-trading scoreboard

Updated 2026-12-30 02:55 UTC. Fake money only.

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

**Alert scorecard** (22932 FOMO alerts logged, 337 bought; 8974 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 20748 | -23% | -31% | 25% | +2% | -24% |
| 6 hours | 20521 | -13% | -57% | 18% | -18% | -13% |
| 24 hours | 20152 | +144% | -74% | 15% | -20% | +147% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 28 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 8135 | -12% | -19% | 29% |
| 1 hour | Not trending | 12587 | -31% | -43% | 22% |
| 1 hour | Graduated | 16164 | -12% | -18% | 29% |
| 1 hour | Still bonding | 4580 | -63% | -100% | 10% |
| 6 hours | Trending | 8050 | -29% | -44% | 20% |
| 6 hours | Not trending | 12445 | -3% | -66% | 16% |
| 6 hours | Graduated | 16011 | +3% | -42% | 21% |
| 6 hours | Still bonding | 4506 | -71% | -100% | 7% |
| 24 hours | Trending | 7913 | -25% | -65% | 17% |
| 24 hours | Not trending | 12213 | +254% | -79% | 13% |
| 24 hours | Graduated | 15722 | +7% | -62% | 17% |
| 24 hours | Still bonding | 4426 | +632% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 6373 | -13% | -20% | 29% |
| 1 hour | Not copycat | 14375 | -28% | -37% | 23% |
| 6 hours | Copycat | 6311 | -27% | -46% | 20% |
| 6 hours | Not copycat | 14210 | -7% | -63% | 17% |
| 24 hours | Copycat | 6165 | -37% | -70% | 12% |
| 24 hours | Not copycat | 13987 | +224% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 8974 | -18% | -28% | +166% | -58% | -37% | -76% |
| skip: only … top traders still holding | 6989 | -39% | -59% | -52% | -78% | -52% | -85% |
| skip: top traders already selling | 6572 | -20% | -42% | -41% | -70% | +480% | -83% |
| skip: coin is … min old | 3970 | -5% | -9% | -14% | -24% | -23% | -47% |
| skip: market cap $… outside range | 1741 | -7% | -3% | +269% | -10% | +272% | -25% |
| skip: liquidity only $… | 1337 | -55% | -100% | -63% | -100% | +15% | -100% |
| skip: no DEX Screener price yet | 787 | - | - | - | - | - | - |
| skip: top traders only bought $… | 779 | -24% | -8% | -24% | -19% | -32% | -46% |
| skip: bet $… is under the $… minimum buy | 166 | -16% | -55% | -39% | -82% | -30% | -91% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: already up …% since the alert | 44 | -11% | -45% | -44% | -71% | -74% | -91% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: coin launch time unknown | 26 | +1% | +4% | +25% | +46% | +132% | +21% |
| skip: big-name copycat (…) | 16 | -5% | -65% | -86% | -92% | -88% | -95% |

## Coinbase trend rules

- Not started yet.
