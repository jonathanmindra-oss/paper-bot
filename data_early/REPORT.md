# Paper-trading scoreboard

Updated 2026-12-04 03:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $102.23 (+2.2%) = cash $98.38 + open coins $3.85 (started $100.00)
- Closed trades: 18 | wins 6 | open 1
- Profit: +$4.66 | average win +$8.59 | average loss -$3.91
- Profit without the single best trade: -$7.98
- How trades ended: stop loss 12, take profit 6

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Totem | 12-04 03:35 | $6.28 | -38% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 17:30 | BITCOPE | -$2.77 | stop loss (-46%) |
| 12-03 19:40 | QOGE | -$4.22 | stop loss (-73%) |
| 12-03 20:45 | ClownFlare | -$4.67 | stop loss (-85%) |
| 12-03 20:55 | 8GG8S9iV | -$5.29 | stop loss (-96%) |
| 12-03 21:35 | BTC | -$3.90 | stop loss (-75%) |
| 12-03 21:35 | OPCAT | +$12.64 | take profit (+266%) |
| 12-03 22:20 | OPCAT | +$7.08 | take profit (+135%) |
| 12-04 00:40 | 4V8HWs74 | -$4.37 | stop loss (-74%) |
| 12-04 02:20 | MINECRAFT2 | +$5.74 | take profit (+107%) |
| 12-04 03:35 | MOOSUZY | +$6.04 | take profit (+106%) |

**Alert scorecard** (961 FOMO alerts logged, 19 bought; 268 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 856 | -20% | -25% | 28% | -11% | -20% |
| 6 hours | 613 | -37% | -46% | 25% | -71% | -36% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 369 | -17% | -21% | 25% |
| 1 hour | Not trending | 487 | -22% | -31% | 29% |
| 1 hour | Graduated | 716 | -9% | -18% | 30% |
| 1 hour | Still bonding | 140 | -73% | -100% | 14% |
| 6 hours | Trending | 271 | -36% | -44% | 24% |
| 6 hours | Not trending | 342 | -37% | -47% | 25% |
| 6 hours | Graduated | 524 | -29% | -36% | 28% |
| 6 hours | Still bonding | 89 | -81% | -100% | 9% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 385 | -4% | -19% | 30% |
| 1 hour | Not copycat | 471 | -33% | -32% | 26% |
| 6 hours | Copycat | 256 | -36% | -49% | 21% |
| 6 hours | Not copycat | 357 | -37% | -43% | 28% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: top traders already selling | 276 | -23% | -38% | -52% | -73% | - | - |
| skip: only … top traders still holding | 268 | -30% | -60% | -53% | -73% | - | - |
| skip: under … FOMO traders | 268 | -18% | -38% | +10153% | -72% | - | - |
| skip: coin is … min old | 180 | -7% | -12% | -18% | -22% | - | - |
| skip: market cap $… outside range | 121 | -5% | -1% | +1% | +4% | - | - |
| skip: liquidity only $… | 44 | -67% | -100% | -77% | -100% | - | - |
| skip: top traders only bought $… | 25 | -3% | +1% | -7% | +0% | - | - |
| skip: no DEX Screener price yet | 20 | - | - | - | - | - | - |
| skip: already holding it | 4 | +41% | +59% | -41% | -41% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -45% | -45% | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
