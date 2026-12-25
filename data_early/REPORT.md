# Paper-trading scoreboard

Updated 2026-12-25 01:30 UTC. Fake money only.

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

**Alert scorecard** (18699 FOMO alerts logged, 337 bought; 7465 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 16888 | -21% | -28% | 26% | +2% | -22% |
| 6 hours | 16706 | -6% | -54% | 19% | -18% | -6% |
| 24 hours | 16325 | +185% | -72% | 15% | -20% | +190% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 6657 | -11% | -18% | 29% |
| 1 hour | Not trending | 10208 | -28% | -40% | 23% |
| 1 hour | Graduated | 13198 | -10% | -17% | 30% |
| 1 hour | Still bonding | 3686 | -59% | -100% | 10% |
| 6 hours | Trending | 6583 | -28% | -43% | 20% |
| 6 hours | Not trending | 10100 | +9% | -63% | 18% |
| 6 hours | Graduated | 13066 | +11% | -39% | 22% |
| 6 hours | Still bonding | 3636 | -68% | -100% | 7% |
| 24 hours | Trending | 6442 | -28% | -65% | 16% |
| 24 hours | Not trending | 9860 | +325% | -77% | 13% |
| 24 hours | Graduated | 12788 | +12% | -61% | 17% |
| 24 hours | Still bonding | 3533 | +813% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 5398 | -11% | -18% | 30% |
| 1 hour | Not copycat | 11490 | -26% | -35% | 24% |
| 6 hours | Copycat | 5337 | -25% | -43% | 21% |
| 6 hours | Not copycat | 11369 | +3% | -61% | 17% |
| 24 hours | Copycat | 5223 | -33% | -69% | 12% |
| 24 hours | Not copycat | 11102 | +288% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 7465 | -17% | -28% | +206% | -58% | -36% | -76% |
| skip: only … top traders still holding | 5455 | -39% | -59% | -51% | -77% | -52% | -85% |
| skip: top traders already selling | 5430 | -17% | -40% | -38% | -69% | +597% | -82% |
| skip: coin is … min old | 3392 | -4% | -8% | -13% | -23% | -24% | -47% |
| skip: market cap $… outside range | 1526 | -6% | -2% | +308% | -9% | +308% | -23% |
| skip: liquidity only $… | 1002 | -47% | -100% | -61% | -100% | +5% | -100% |
| skip: no DEX Screener price yet | 697 | - | - | - | - | - | - |
| skip: top traders only bought $… | 612 | -21% | -7% | -23% | -16% | -32% | -41% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: already up …% since the alert | 33 | -21% | -47% | -65% | -75% | -84% | -92% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: bet $… is under the $… minimum buy | 31 | -21% | -39% | -59% | -76% | -42% | -88% |
| skip: big-name copycat (…) | 10 | -50% | -69% | -91% | -92% | -89% | -96% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
