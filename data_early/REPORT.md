# Paper-trading scoreboard

Updated 2026-12-11 13:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $34.70 (-65.3%) = cash $31.45 + open coins $3.25 (started $100.00)
- Closed trades: 140 | wins 34 | open 2
- Profit: -$63.53 | average win +$5.22 | average loss -$2.27
- Profit without the single best trade: -$76.17
- How trades ended: stop loss 105, take profit 34, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | -34% |
| T37 | 12-10 22:05 | $2.29 | -37% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 18:10 | ALPHABET | -$1.44 | stop loss (-58%) |
| 12-10 18:50 | ABTC | -$1.15 | stop loss (-48%) |
| 12-10 23:05 | PIXIE | +$2.72 | take profit (+123%) |
| 12-10 22:35 | billy | -$1.00 | stop loss (-42%) |
| 12-10 22:55 | 5TPuT3xi | -$0.98 | stop loss (-43%) |
| 12-10 23:45 | 3RD | -$1.31 | stop loss (-55%) |
| 12-11 00:35 | BDY | -$1.04 | stop loss (-45%) |
| 12-11 00:50 | VOICES | -$1.25 | stop loss (-54%) |
| 12-11 03:35 | Sasha | +$2.12 | take profit (+104%) |
| 12-11 05:05 | keith | -$1.01 | stop loss (-44%) |

**Alert scorecard** (6790 FOMO alerts logged, 142 bought; 2536 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 6228 | -21% | -30% | 25% | +20% | -22% |
| 6 hours | 6043 | -36% | -56% | 19% | -33% | -36% |
| 24 hours | 5352 | -37% | -75% | 15% | -17% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2471 | -13% | -21% | 28% |
| 1 hour | Not trending | 3753 | -26% | -41% | 24% |
| 1 hour | Graduated | 4827 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1397 | -56% | -100% | 10% |
| 6 hours | Trending | 2385 | -30% | -46% | 20% |
| 6 hours | Not trending | 3654 | -40% | -64% | 18% |
| 6 hours | Graduated | 4676 | -28% | -42% | 22% |
| 6 hours | Still bonding | 1363 | -64% | -100% | 8% |
| 24 hours | Trending | 2091 | -29% | -67% | 16% |
| 24 hours | Not trending | 3257 | -42% | -79% | 14% |
| 24 hours | Graduated | 4132 | -29% | -63% | 17% |
| 24 hours | Still bonding | 1216 | -64% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2328 | -10% | -18% | 31% |
| 1 hour | Not copycat | 3900 | -28% | -41% | 22% |
| 6 hours | Copycat | 2208 | -25% | -43% | 24% |
| 6 hours | Not copycat | 3835 | -42% | -65% | 16% |
| 24 hours | Copycat | 1990 | -23% | -69% | 15% |
| 24 hours | Not copycat | 3362 | -46% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2536 | -19% | -32% | +672% | -68% | -42% | -86% |
| skip: only … top traders still holding | 2085 | -40% | -65% | -52% | -79% | -47% | -87% |
| skip: top traders already selling | 1928 | -24% | -41% | -42% | -70% | -49% | -82% |
| skip: coin is … min old | 1187 | -5% | -9% | -15% | -26% | -18% | -51% |
| skip: market cap $… outside range | 577 | -4% | -2% | -8% | -5% | -15% | -12% |
| skip: liquidity only $… | 359 | -17% | -100% | -41% | -100% | -39% | -100% |
| skip: top traders only bought $… | 241 | -20% | -5% | -21% | -6% | -25% | -25% |
| skip: no DEX Screener price yet | 183 | - | - | - | - | - | - |
| skip: already holding it | 49 | +29% | -38% | -45% | -76% | +4% | -90% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 15 | -15% | -51% | -77% | -80% | -87% | -91% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -89% | -90% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
