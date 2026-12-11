# Paper-trading scoreboard

Updated 2026-12-11 17:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $37.07 (-62.9%) = cash $33.59 + open coins $3.48 (started $100.00)
- Closed trades: 143 | wins 35 | open 1
- Profit: -$63.68 | average win +$5.13 | average loss -$2.25
- Profit without the single best trade: -$76.32
- How trades ended: stop loss 107, take profit 35, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | +28% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 23:05 | PIXIE | +$2.72 | take profit (+123%) |
| 12-10 22:35 | billy | -$1.00 | stop loss (-42%) |
| 12-10 22:55 | 5TPuT3xi | -$0.98 | stop loss (-43%) |
| 12-10 23:45 | 3RD | -$1.31 | stop loss (-55%) |
| 12-11 00:35 | BDY | -$1.04 | stop loss (-45%) |
| 12-11 00:50 | VOICES | -$1.25 | stop loss (-54%) |
| 12-11 03:35 | Sasha | +$2.12 | take profit (+104%) |
| 12-11 05:05 | keith | -$1.01 | stop loss (-44%) |
| 12-11 13:50 | LIMINAL | -$1.31 | stop loss (-59%) |
| 12-11 17:00 | BfYb7sdw | +$2.17 | take profit (+110%) |

**Alert scorecard** (6993 FOMO alerts logged, 144 bought; 2583 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 6397 | -21% | -30% | 26% | +20% | -22% |
| 6 hours | 6226 | -36% | -56% | 19% | -33% | -36% |
| 24 hours | 5526 | -38% | -75% | 14% | -16% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2549 | -14% | -21% | 28% |
| 1 hour | Not trending | 3844 | -26% | -41% | 24% |
| 1 hour | Graduated | 4963 | -11% | -17% | 30% |
| 1 hour | Still bonding | 1430 | -56% | -100% | 10% |
| 6 hours | Trending | 2471 | -30% | -45% | 20% |
| 6 hours | Not trending | 3751 | -40% | -64% | 18% |
| 6 hours | Graduated | 4825 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1397 | -64% | -100% | 8% |
| 24 hours | Trending | 2167 | -30% | -67% | 15% |
| 24 hours | Not trending | 3355 | -43% | -79% | 13% |
| 24 hours | Graduated | 4267 | -30% | -63% | 16% |
| 24 hours | Still bonding | 1255 | -64% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2409 | -10% | -17% | 32% |
| 1 hour | Not copycat | 3988 | -28% | -41% | 22% |
| 6 hours | Copycat | 2326 | -26% | -42% | 24% |
| 6 hours | Not copycat | 3900 | -42% | -65% | 16% |
| 24 hours | Copycat | 2039 | -23% | -69% | 15% |
| 24 hours | Not copycat | 3487 | -47% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2583 | -19% | -32% | +651% | -67% | -43% | -86% |
| skip: only … top traders still holding | 2165 | -40% | -65% | -53% | -79% | -48% | -88% |
| skip: top traders already selling | 1960 | -24% | -41% | -41% | -68% | -50% | -82% |
| skip: coin is … min old | 1221 | -5% | -9% | -15% | -25% | -19% | -51% |
| skip: market cap $… outside range | 617 | -4% | -1% | -8% | -5% | -17% | -13% |
| skip: liquidity only $… | 364 | -18% | -100% | -42% | -100% | -41% | -100% |
| skip: top traders only bought $… | 249 | -20% | -5% | -21% | -7% | -27% | -27% |
| skip: no DEX Screener price yet | 184 | - | - | - | - | - | - |
| skip: already holding it | 50 | +30% | -36% | -45% | -76% | +2% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 15 | -15% | -51% | -77% | -80% | -87% | -91% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -89% | -90% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
