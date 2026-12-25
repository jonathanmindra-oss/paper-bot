# Paper-trading scoreboard

Updated 2026-12-25 16:10 UTC. Fake money only.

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

**Alert scorecard** (19162 FOMO alerts logged, 337 bought; 7640 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 17308 | -22% | -29% | 26% | +2% | -22% |
| 6 hours | 17148 | -7% | -55% | 19% | -18% | -7% |
| 24 hours | 16617 | +181% | -73% | 15% | -20% | +186% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 6814 | -11% | -19% | 29% |
| 1 hour | Not trending | 10471 | -28% | -41% | 23% |
| 1 hour | Graduated | 13516 | -11% | -17% | 30% |
| 1 hour | Still bonding | 3788 | -60% | -100% | 10% |
| 6 hours | Trending | 6750 | -28% | -43% | 20% |
| 6 hours | Not trending | 10375 | +7% | -64% | 18% |
| 6 hours | Graduated | 13381 | +10% | -40% | 22% |
| 6 hours | Still bonding | 3763 | -69% | -100% | 7% |
| 24 hours | Trending | 6548 | -28% | -65% | 16% |
| 24 hours | Not trending | 10046 | +318% | -78% | 13% |
| 24 hours | Graduated | 13001 | +11% | -61% | 17% |
| 24 hours | Still bonding | 3612 | +794% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 5483 | -11% | -19% | 30% |
| 1 hour | Not copycat | 11825 | -26% | -36% | 24% |
| 6 hours | Copycat | 5452 | -26% | -44% | 21% |
| 6 hours | Not copycat | 11696 | +2% | -61% | 17% |
| 24 hours | Copycat | 5299 | -34% | -69% | 12% |
| 24 hours | Not copycat | 11318 | +282% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 7640 | -17% | -28% | +202% | -57% | -37% | -76% |
| skip: only … top traders still holding | 5632 | -39% | -60% | -52% | -77% | -51% | -85% |
| skip: top traders already selling | 5524 | -17% | -40% | -38% | -69% | +586% | -82% |
| skip: coin is … min old | 3449 | -4% | -9% | -13% | -23% | -24% | -47% |
| skip: market cap $… outside range | 1548 | -6% | -2% | +304% | -9% | +305% | -23% |
| skip: liquidity only $… | 1069 | -50% | -100% | -63% | -100% | +3% | -100% |
| skip: no DEX Screener price yet | 702 | - | - | - | - | - | - |
| skip: top traders only bought $… | 631 | -21% | -8% | -24% | -16% | -32% | -40% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: bet $… is under the $… minimum buy | 52 | -20% | -45% | -49% | -76% | -46% | -90% |
| skip: already up …% since the alert | 34 | -4% | -43% | -43% | -73% | -83% | -91% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: big-name copycat (…) | 10 | -50% | -69% | -91% | -92% | -89% | -96% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
