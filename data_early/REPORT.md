# Paper-trading scoreboard

Updated 2026-12-24 01:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $4.46 (-95.5%) = cash $2.49 + open coins $1.97 (started $100.00)
- Closed trades: 335 | wins 85 | open 1
- Profit: -$95.51 | average win +$3.81 | average loss -$1.68
- Profit without the single best trade: -$108.15
- How trades ended: stop loss 248, take profit 83, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ELLIGATOR | 12-24 01:10 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 21:10 | 干嘛猫 | -$0.93 | stop loss (-45%) |
| 12-22 20:50 | botbook | -$1.17 | stop loss (-58%) |
| 12-22 22:45 | Anikura | -$0.90 | stop loss (-44%) |
| 12-22 23:30 | LUG | -$0.98 | stop loss (-48%) |
| 12-23 18:50 | Harvo | +$2.87 | take profit (+149%) |
| 12-23 19:15 | boids | +$3.00 | take profit (+155%) |
| 12-23 22:45 | KoBpfB6P | -$1.34 | stop loss (-66%) |
| 12-23 23:35 | 6EPwAh9r | -$0.84 | stop loss (-41%) |
| 12-23 23:35 | G95tVtDY | -$1.19 | stop loss (-59%) |
| 12-23 23:40 | bobbles | -$0.94 | stop loss (-46%) |

**Alert scorecard** (17990 FOMO alerts logged, 336 bought; 7205 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 16289 | -21% | -28% | 26% | +3% | -21% |
| 6 hours | 16071 | -4% | -54% | 19% | -17% | -4% |
| 24 hours | 15437 | +196% | -72% | 14% | -19% | +201% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 6423 | -11% | -18% | 29% |
| 1 hour | Not trending | 9843 | -27% | -39% | 24% |
| 1 hour | Graduated | 12763 | -11% | -17% | 30% |
| 1 hour | Still bonding | 3522 | -58% | -100% | 10% |
| 6 hours | Trending | 6352 | -28% | -43% | 20% |
| 6 hours | Not trending | 9696 | +11% | -62% | 18% |
| 6 hours | Graduated | 12600 | +13% | -39% | 22% |
| 6 hours | Still bonding | 3467 | -67% | -100% | 7% |
| 24 hours | Trending | 6067 | -29% | -65% | 16% |
| 24 hours | Not trending | 9347 | +343% | -77% | 13% |
| 24 hours | Graduated | 12083 | +12% | -61% | 17% |
| 24 hours | Still bonding | 3350 | +862% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 5213 | -11% | -18% | 30% |
| 1 hour | Not copycat | 11076 | -25% | -35% | 24% |
| 6 hours | Copycat | 5166 | -25% | -42% | 22% |
| 6 hours | Not copycat | 10905 | +5% | -61% | 17% |
| 24 hours | Copycat | 5004 | -33% | -69% | 12% |
| 24 hours | Not copycat | 10433 | +306% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 7205 | -17% | -28% | +220% | -57% | -35% | -76% |
| skip: top traders already selling | 5220 | -17% | -40% | -38% | -69% | +646% | -82% |
| skip: only … top traders still holding | 5185 | -39% | -59% | -52% | -78% | -53% | -85% |
| skip: coin is … min old | 3278 | -4% | -8% | -13% | -23% | -24% | -47% |
| skip: market cap $… outside range | 1503 | -5% | -2% | +316% | -9% | +318% | -23% |
| skip: liquidity only $… | 970 | -46% | -100% | -59% | -100% | -32% | -100% |
| skip: no DEX Screener price yet | 671 | - | - | - | - | - | - |
| skip: top traders only bought $… | 590 | -20% | -7% | -23% | -16% | -31% | -40% |
| skip: already holding it | 135 | -1% | -32% | -27% | -65% | -10% | -87% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 30 | -16% | -37% | -68% | -75% | -84% | -92% |
| skip: bet $… is under the $… minimum buy | 23 | -37% | -46% | -57% | -82% | -90% | -92% |
| skip: big-name copycat (…) | 10 | -50% | -69% | -91% | -92% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
