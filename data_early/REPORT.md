# Paper-trading scoreboard

Updated 2027-01-02 20:00 UTC. Fake money only.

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

**Alert scorecard** (26809 FOMO alerts logged, 337 bought; 10464 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 24480 | -23% | -31% | 25% | +2% | -23% |
| 6 hours | 24135 | -16% | -57% | 18% | -18% | -16% |
| 24 hours | 23143 | +200% | -74% | 15% | -20% | +203% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 41 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 9438 | -12% | -19% | 29% |
| 1 hour | Not trending | 15003 | -29% | -42% | 23% |
| 1 hour | Graduated | 19122 | -11% | -18% | 30% |
| 1 hour | Still bonding | 5354 | -63% | -100% | 9% |
| 6 hours | Trending | 9308 | -28% | -44% | 21% |
| 6 hours | Not trending | 14788 | -8% | -66% | 16% |
| 6 hours | Graduated | 18815 | -0% | -42% | 21% |
| 6 hours | Still bonding | 5316 | -70% | -100% | 7% |
| 24 hours | Trending | 8978 | +180% | -66% | 17% |
| 24 hours | Not trending | 14139 | +213% | -79% | 13% |
| 24 hours | Graduated | 17991 | +104% | -63% | 17% |
| 24 hours | Still bonding | 5148 | +533% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 7352 | -13% | -21% | 29% |
| 1 hour | Not copycat | 17128 | -27% | -36% | 24% |
| 6 hours | Copycat | 7264 | -28% | -47% | 20% |
| 6 hours | Not copycat | 16871 | -10% | -63% | 17% |
| 24 hours | Copycat | 6959 | -37% | -71% | 12% |
| 24 hours | Not copycat | 16184 | +301% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 10464 | -17% | -28% | +137% | -59% | -38% | -78% |
| skip: only … top traders still holding | 8441 | -38% | -57% | -50% | -77% | -52% | -84% |
| skip: top traders already selling | 7582 | -18% | -41% | -39% | -70% | +424% | -83% |
| skip: coin is … min old | 4548 | -4% | -9% | -14% | -25% | +409% | -48% |
| skip: market cap $… outside range | 2092 | -7% | -3% | +222% | -11% | +229% | -26% |
| skip: liquidity only $… | 1551 | -54% | -100% | -61% | -100% | +8% | -100% |
| skip: top traders only bought $… | 902 | -23% | -10% | -25% | -21% | -32% | -47% |
| skip: no DEX Screener price yet | 812 | - | - | - | - | - | - |
| skip: bet $… is under the $… minimum buy | 266 | -15% | -52% | -39% | -82% | -40% | -90% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: already up …% since the alert | 54 | -10% | -45% | -43% | -75% | -76% | -91% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: coin launch time unknown | 29 | +1% | -4% | +21% | +26% | +127% | +21% |
| skip: big-name copycat (…) | 27 | -11% | -47% | -30% | -90% | -35% | -94% |

## Coinbase trend rules

- Not started yet.
