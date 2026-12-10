# Paper-trading scoreboard

Updated 2026-12-10 23:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $37.76 (-62.2%) = cash $31.60 + open coins $6.16 (started $100.00)
- Closed trades: 135 | wins 33 | open 3
- Profit: -$61.04 | average win +$5.31 | average loss -$2.32
- Profit without the single best trade: -$73.68
- How trades ended: stop loss 101, take profit 33, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | -5% |
| T37 | 12-10 22:05 | $2.29 | -12% |
| 3RD | 12-10 23:20 | $2.34 | -32% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 09:15 | DEBTDOG | -$2.33 | stop loss (-87%) |
| 12-10 15:40 | LHASO | -$1.33 | stop loss (-52%) |
| 12-10 16:15 | PUMPFILES | -$2.07 | stop loss (-84%) |
| 12-10 16:35 | bob | +$3.14 | take profit (+140%) |
| 12-10 17:50 | Satoimo | -$1.16 | stop loss (-45%) |
| 12-10 18:10 | ALPHABET | -$1.44 | stop loss (-58%) |
| 12-10 18:50 | ABTC | -$1.15 | stop loss (-48%) |
| 12-10 23:05 | PIXIE | +$2.72 | take profit (+123%) |
| 12-10 22:35 | billy | -$1.00 | stop loss (-42%) |
| 12-10 22:55 | 5TPuT3xi | -$0.98 | stop loss (-43%) |

**Alert scorecard** (6256 FOMO alerts logged, 138 bought; 2367 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5683 | -21% | -31% | 25% | +24% | -22% |
| 6 hours | 5508 | -36% | -56% | 19% | -32% | -36% |
| 24 hours | 4900 | -36% | -75% | 14% | -16% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2229 | -14% | -21% | 28% |
| 1 hour | Not trending | 3450 | -26% | -41% | 24% |
| 1 hour | Graduated | 4396 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1283 | -56% | -100% | 10% |
| 6 hours | Trending | 2158 | -29% | -45% | 20% |
| 6 hours | Not trending | 3346 | -40% | -64% | 18% |
| 6 hours | Graduated | 4251 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1253 | -63% | -100% | 8% |
| 24 hours | Trending | 1914 | -27% | -67% | 16% |
| 24 hours | Not trending | 2982 | -42% | -79% | 14% |
| 24 hours | Graduated | 3796 | -28% | -63% | 17% |
| 24 hours | Still bonding | 1100 | -64% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2074 | -11% | -18% | 31% |
| 1 hour | Not copycat | 3609 | -27% | -41% | 22% |
| 6 hours | Copycat | 2035 | -24% | -42% | 25% |
| 6 hours | Not copycat | 3473 | -42% | -65% | 16% |
| 24 hours | Copycat | 1839 | -21% | -69% | 14% |
| 24 hours | Not copycat | 3061 | -45% | -79% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2367 | -20% | -32% | +741% | -68% | -45% | -87% |
| skip: only … top traders still holding | 1928 | -41% | -66% | -53% | -80% | -46% | -88% |
| skip: top traders already selling | 1730 | -25% | -42% | -42% | -70% | -48% | -83% |
| skip: coin is … min old | 1100 | -5% | -9% | -14% | -26% | -18% | -51% |
| skip: market cap $… outside range | 533 | -5% | -2% | -7% | -4% | -14% | -11% |
| skip: liquidity only $… | 336 | -13% | -100% | -38% | -100% | -39% | -100% |
| skip: top traders only bought $… | 229 | -18% | -4% | -20% | -5% | -23% | -25% |
| skip: no DEX Screener price yet | 175 | - | - | - | - | - | - |
| skip: already holding it | 48 | +29% | -40% | -48% | -76% | +6% | -91% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -80% | -89% |
| skip: already up …% since the alert | 15 | -11% | -44% | -75% | -77% | -86% | -91% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
