# Paper-trading scoreboard

Updated 2026-12-29 04:06 UTC. Fake money only.

**Problem: the memes bot failed on its last run (2026-12-29 04:06 UTC): HTTPError: HTTP Error 503: Service Unavailable. Last good run: 2026-12-29 04:00.**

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

**Alert scorecard** (22235 FOMO alerts logged, 337 bought; 8620 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 20153 | -23% | -31% | 25% | +2% | -24% |
| 6 hours | 20007 | -13% | -57% | 18% | -18% | -13% |
| 24 hours | 19502 | +150% | -74% | 14% | -20% | +153% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 28 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 7913 | -12% | -19% | 29% |
| 1 hour | Not trending | 12214 | -31% | -43% | 22% |
| 1 hour | Graduated | 15722 | -12% | -18% | 29% |
| 1 hour | Still bonding | 4427 | -63% | -100% | 9% |
| 6 hours | Trending | 7868 | -29% | -44% | 20% |
| 6 hours | Not trending | 12113 | -2% | -66% | 16% |
| 6 hours | Graduated | 15612 | +4% | -42% | 21% |
| 6 hours | Still bonding | 4391 | -71% | -100% | 7% |
| 24 hours | Trending | 7700 | -25% | -65% | 17% |
| 24 hours | Not trending | 11776 | +265% | -79% | 13% |
| 24 hours | Graduated | 15222 | +8% | -62% | 17% |
| 24 hours | Still bonding | 4276 | +657% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 6165 | -14% | -21% | 29% |
| 1 hour | Not copycat | 13988 | -28% | -37% | 23% |
| 6 hours | Copycat | 6134 | -27% | -46% | 20% |
| 6 hours | Not copycat | 13873 | -6% | -63% | 17% |
| 24 hours | Copycat | 5991 | -37% | -70% | 12% |
| 24 hours | Not copycat | 13511 | +233% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 8620 | -18% | -28% | +174% | -58% | -38% | -76% |
| skip: only … top traders still holding | 6690 | -40% | -60% | -52% | -78% | -53% | -85% |
| skip: top traders already selling | 6408 | -20% | -42% | -41% | -70% | +496% | -82% |
| skip: coin is … min old | 3894 | -4% | -9% | -14% | -24% | -25% | -47% |
| skip: market cap $… outside range | 1676 | -7% | -3% | +277% | -10% | +277% | -25% |
| skip: liquidity only $… | 1298 | -55% | -100% | -62% | -100% | +19% | -100% |
| skip: no DEX Screener price yet | 768 | - | - | - | - | - | - |
| skip: top traders only bought $… | 758 | -24% | -9% | -24% | -19% | -33% | -47% |
| skip: bet $… is under the $… minimum buy | 158 | -18% | -54% | -43% | -83% | -23% | -90% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: already up …% since the alert | 42 | -9% | -45% | -44% | -73% | -73% | -91% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: coin launch time unknown | 25 | +1% | +4% | +25% | +46% | +159% | +210% |
| skip: big-name copycat (…) | 13 | -30% | -68% | -84% | -92% | -89% | -96% |

## Coinbase trend rules

- Not started yet.
