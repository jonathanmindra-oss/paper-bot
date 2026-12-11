# Paper-trading scoreboard

Updated 2026-12-11 16:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $34.20 (-65.8%) = cash $29.37 + open coins $4.83 (started $100.00)
- Closed trades: 142 | wins 34 | open 2
- Profit: -$65.85 | average win +$5.22 | average loss -$2.25
- Profit without the single best trade: -$78.49
- How trades ended: stop loss 107, take profit 34, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | -15% |
| BfYb7sdw | 12-11 16:15 | $2.05 | +23% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-11 13:45 | T37 | -$1.01 | stop loss (-43%) |
| 12-10 23:05 | PIXIE | +$2.72 | take profit (+123%) |
| 12-10 22:35 | billy | -$1.00 | stop loss (-42%) |
| 12-10 22:55 | 5TPuT3xi | -$0.98 | stop loss (-43%) |
| 12-10 23:45 | 3RD | -$1.31 | stop loss (-55%) |
| 12-11 00:35 | BDY | -$1.04 | stop loss (-45%) |
| 12-11 00:50 | VOICES | -$1.25 | stop loss (-54%) |
| 12-11 03:35 | Sasha | +$2.12 | take profit (+104%) |
| 12-11 05:05 | keith | -$1.01 | stop loss (-44%) |
| 12-11 13:50 | LIMINAL | -$1.31 | stop loss (-59%) |

**Alert scorecard** (6951 FOMO alerts logged, 144 bought; 2577 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 6364 | -21% | -30% | 26% | +20% | -22% |
| 6 hours | 6213 | -36% | -56% | 19% | -33% | -36% |
| 24 hours | 5476 | -38% | -75% | 14% | -15% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2534 | -14% | -21% | 28% |
| 1 hour | Not trending | 3826 | -26% | -41% | 24% |
| 1 hour | Graduated | 4935 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1425 | -56% | -100% | 10% |
| 6 hours | Trending | 2468 | -30% | -45% | 20% |
| 6 hours | Not trending | 3741 | -40% | -64% | 18% |
| 6 hours | Graduated | 4813 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1396 | -64% | -100% | 8% |
| 24 hours | Trending | 2142 | -30% | -68% | 16% |
| 24 hours | Not trending | 3330 | -43% | -79% | 14% |
| 24 hours | Graduated | 4223 | -30% | -63% | 16% |
| 24 hours | Still bonding | 1249 | -64% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2395 | -10% | -17% | 31% |
| 1 hour | Not copycat | 3969 | -28% | -41% | 22% |
| 6 hours | Copycat | 2321 | -26% | -43% | 24% |
| 6 hours | Not copycat | 3892 | -42% | -65% | 16% |
| 24 hours | Copycat | 2022 | -23% | -70% | 15% |
| 24 hours | Not copycat | 3454 | -46% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2577 | -20% | -32% | +655% | -67% | -43% | -86% |
| skip: only … top traders still holding | 2149 | -40% | -66% | -53% | -79% | -48% | -87% |
| skip: top traders already selling | 1945 | -24% | -41% | -41% | -68% | -50% | -82% |
| skip: coin is … min old | 1218 | -5% | -9% | -15% | -25% | -19% | -52% |
| skip: market cap $… outside range | 611 | -4% | -1% | -8% | -5% | -16% | -13% |
| skip: liquidity only $… | 364 | -17% | -100% | -42% | -100% | -40% | -100% |
| skip: top traders only bought $… | 247 | -20% | -5% | -21% | -7% | -26% | -27% |
| skip: no DEX Screener price yet | 184 | - | - | - | - | - | - |
| skip: already holding it | 50 | +29% | -38% | -45% | -76% | +2% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 15 | -15% | -51% | -77% | -80% | -87% | -91% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -89% | -90% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
