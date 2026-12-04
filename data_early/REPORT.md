# Paper-trading scoreboard

Updated 2026-12-04 03:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $104.57 (+4.6%) = cash $98.38 + open coins $6.19 (started $100.00)
- Closed trades: 18 | wins 6 | open 1
- Profit: +$4.66 | average win +$8.59 | average loss -$3.91
- Profit without the single best trade: -$7.98
- How trades ended: stop loss 12, take profit 6

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Totem | 12-04 03:35 | $6.28 | -1% |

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

**Alert scorecard** (954 FOMO alerts logged, 19 bought; 262 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 854 | -20% | -24% | 28% | -11% | -20% |
| 6 hours | 599 | -37% | -46% | 26% | -71% | -36% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 369 | -17% | -21% | 25% |
| 1 hour | Not trending | 485 | -22% | -30% | 29% |
| 1 hour | Graduated | 714 | -9% | -18% | 30% |
| 1 hour | Still bonding | 140 | -73% | -100% | 14% |
| 6 hours | Trending | 265 | -36% | -44% | 25% |
| 6 hours | Not trending | 334 | -37% | -47% | 26% |
| 6 hours | Graduated | 510 | -29% | -35% | 28% |
| 6 hours | Still bonding | 89 | -81% | -100% | 9% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 385 | -4% | -19% | 30% |
| 1 hour | Not copycat | 469 | -33% | -31% | 26% |
| 6 hours | Copycat | 248 | -36% | -49% | 22% |
| 6 hours | Not copycat | 351 | -37% | -44% | 28% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: top traders already selling | 275 | -23% | -38% | -52% | -73% | - | - |
| skip: only … top traders still holding | 267 | -30% | -60% | -53% | -72% | - | - |
| skip: under … FOMO traders | 262 | -18% | -39% | +10336% | -73% | - | - |
| skip: coin is … min old | 177 | -7% | -10% | -18% | -21% | - | - |
| skip: market cap $… outside range | 120 | -5% | -1% | +2% | +4% | - | - |
| skip: liquidity only $… | 43 | -67% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 25 | -3% | +1% | -7% | +9% | - | - |
| skip: no DEX Screener price yet | 20 | - | - | - | - | - | - |
| skip: already holding it | 4 | +41% | +59% | -41% | -41% | - | - |
| skip: bought it recently | 3 | -19% | -21% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
