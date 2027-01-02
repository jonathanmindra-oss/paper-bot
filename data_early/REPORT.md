# Paper-trading scoreboard

Updated 2027-01-02 05:25 UTC. Fake money only.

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

**Alert scorecard** (26005 FOMO alerts logged, 337 bought; 10279 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 23715 | -23% | -31% | 25% | +2% | -23% |
| 6 hours | 23369 | -16% | -57% | 18% | -18% | -16% |
| 24 hours | 22535 | +206% | -74% | 15% | -20% | +210% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 37 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 9176 | -11% | -19% | 29% |
| 1 hour | Not trending | 14508 | -30% | -43% | 23% |
| 1 hour | Graduated | 18485 | -11% | -18% | 30% |
| 1 hour | Still bonding | 5226 | -63% | -100% | 10% |
| 6 hours | Trending | 9049 | -28% | -44% | 21% |
| 6 hours | Not trending | 14294 | -8% | -66% | 16% |
| 6 hours | Graduated | 18189 | -0% | -42% | 21% |
| 6 hours | Still bonding | 5176 | -70% | -100% | 7% |
| 24 hours | Trending | 8774 | +185% | -66% | 17% |
| 24 hours | Not trending | 13735 | +221% | -79% | 13% |
| 24 hours | Graduated | 17508 | +108% | -63% | 17% |
| 24 hours | Still bonding | 5023 | +549% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 7144 | -13% | -21% | 29% |
| 1 hour | Not copycat | 16571 | -27% | -37% | 24% |
| 6 hours | Copycat | 7012 | -28% | -47% | 20% |
| 6 hours | Not copycat | 16357 | -10% | -63% | 17% |
| 24 hours | Copycat | 6854 | -36% | -71% | 12% |
| 24 hours | Not copycat | 15681 | +312% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 10279 | -17% | -29% | +141% | -59% | -37% | -77% |
| skip: only … top traders still holding | 8191 | -38% | -57% | -49% | -77% | -52% | -84% |
| skip: top traders already selling | 7348 | -19% | -42% | -41% | -70% | +437% | -83% |
| skip: coin is … min old | 4396 | -4% | -9% | -14% | -24% | +416% | -48% |
| skip: market cap $… outside range | 2031 | -7% | -3% | +230% | -10% | +238% | -25% |
| skip: liquidity only $… | 1505 | -53% | -100% | -60% | -100% | +10% | -100% |
| skip: top traders only bought $… | 873 | -24% | -9% | -25% | -21% | -31% | -46% |
| skip: no DEX Screener price yet | 811 | - | - | - | - | - | - |
| skip: bet $… is under the $… minimum buy | 246 | -16% | -54% | -37% | -80% | -38% | -91% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: already up …% since the alert | 51 | -17% | -47% | -47% | -75% | -75% | -91% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: coin launch time unknown | 27 | +1% | +4% | +23% | +27% | +127% | +21% |
| skip: big-name copycat (…) | 21 | -2% | -17% | -30% | -90% | -72% | -95% |

## Coinbase trend rules

- Not started yet.
