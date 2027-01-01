# Paper-trading scoreboard

Updated 2027-01-01 22:15 UTC. Fake money only.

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

**Alert scorecard** (25523 FOMO alerts logged, 337 bought; 10134 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 23237 | -23% | -31% | 25% | +2% | -23% |
| 6 hours | 22878 | -15% | -57% | 18% | -18% | -15% |
| 24 hours | 22357 | +208% | -74% | 15% | -20% | +212% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 28 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 9011 | -12% | -19% | 29% |
| 1 hour | Not trending | 14200 | -30% | -43% | 23% |
| 1 hour | Graduated | 18076 | -12% | -18% | 30% |
| 1 hour | Still bonding | 5157 | -63% | -100% | 10% |
| 6 hours | Trending | 8879 | -29% | -44% | 21% |
| 6 hours | Not trending | 13973 | -7% | -66% | 16% |
| 6 hours | Graduated | 17761 | +0% | -42% | 21% |
| 6 hours | Still bonding | 5113 | -70% | -100% | 7% |
| 24 hours | Trending | 8719 | +186% | -66% | 17% |
| 24 hours | Not trending | 13612 | +223% | -79% | 13% |
| 24 hours | Graduated | 17375 | +109% | -63% | 17% |
| 24 hours | Still bonding | 4978 | +554% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 6979 | -13% | -20% | 29% |
| 1 hour | Not copycat | 16258 | -27% | -37% | 24% |
| 6 hours | Copycat | 6890 | -28% | -47% | 20% |
| 6 hours | Not copycat | 15988 | -10% | -64% | 17% |
| 24 hours | Copycat | 6795 | -36% | -70% | 12% |
| 24 hours | Not copycat | 15562 | +315% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 10134 | -18% | -29% | +144% | -59% | -37% | -77% |
| skip: only … top traders still holding | 8049 | -38% | -57% | -49% | -77% | -52% | -84% |
| skip: top traders already selling | 7195 | -19% | -43% | -42% | -70% | +439% | -83% |
| skip: coin is … min old | 4312 | -4% | -9% | -14% | -24% | +421% | -48% |
| skip: market cap $… outside range | 1987 | -7% | -3% | +237% | -10% | +240% | -25% |
| skip: liquidity only $… | 1481 | -52% | -100% | -60% | -100% | +10% | -100% |
| skip: top traders only bought $… | 859 | -25% | -10% | -25% | -21% | -31% | -46% |
| skip: no DEX Screener price yet | 805 | - | - | - | - | - | - |
| skip: bet $… is under the $… minimum buy | 232 | -14% | -54% | -36% | -81% | -36% | -92% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: already up …% since the alert | 50 | -16% | -49% | -46% | -75% | -75% | -91% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: coin launch time unknown | 27 | +1% | +4% | +23% | +27% | +127% | +21% |
| skip: big-name copycat (…) | 21 | -2% | -17% | -30% | -90% | -90% | -95% |

## Coinbase trend rules

- Not started yet.
