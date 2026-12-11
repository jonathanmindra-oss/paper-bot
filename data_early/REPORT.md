# Paper-trading scoreboard

Updated 2026-12-11 01:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $34.66 (-65.3%) = cash $30.34 + open coins $4.32 (started $100.00)
- Closed trades: 138 | wins 33 | open 2
- Profit: -$64.64 | average win +$5.31 | average loss -$2.29
- Profit without the single best trade: -$77.28
- How trades ended: stop loss 104, take profit 33, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | -17% |
| T37 | 12-10 22:05 | $2.29 | -9% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 16:35 | bob | +$3.14 | take profit (+140%) |
| 12-10 17:50 | Satoimo | -$1.16 | stop loss (-45%) |
| 12-10 18:10 | ALPHABET | -$1.44 | stop loss (-58%) |
| 12-10 18:50 | ABTC | -$1.15 | stop loss (-48%) |
| 12-10 23:05 | PIXIE | +$2.72 | take profit (+123%) |
| 12-10 22:35 | billy | -$1.00 | stop loss (-42%) |
| 12-10 22:55 | 5TPuT3xi | -$0.98 | stop loss (-43%) |
| 12-10 23:45 | 3RD | -$1.31 | stop loss (-55%) |
| 12-11 00:35 | BDY | -$1.04 | stop loss (-45%) |
| 12-11 00:50 | VOICES | -$1.25 | stop loss (-54%) |

**Alert scorecard** (6322 FOMO alerts logged, 140 bought; 2396 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5781 | -21% | -31% | 25% | +22% | -22% |
| 6 hours | 5572 | -36% | -56% | 19% | -32% | -36% |
| 24 hours | 4964 | -36% | -74% | 15% | -15% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2274 | -14% | -21% | 28% |
| 1 hour | Not trending | 3503 | -26% | -41% | 24% |
| 1 hour | Graduated | 4473 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1304 | -56% | -100% | 10% |
| 6 hours | Trending | 2178 | -29% | -45% | 20% |
| 6 hours | Not trending | 3390 | -40% | -64% | 19% |
| 6 hours | Graduated | 4300 | -27% | -41% | 22% |
| 6 hours | Still bonding | 1268 | -64% | -100% | 8% |
| 24 hours | Trending | 1949 | -27% | -67% | 16% |
| 24 hours | Not trending | 3011 | -42% | -79% | 14% |
| 24 hours | Graduated | 3841 | -28% | -63% | 17% |
| 24 hours | Still bonding | 1119 | -63% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2090 | -10% | -18% | 31% |
| 1 hour | Not copycat | 3691 | -28% | -41% | 22% |
| 6 hours | Copycat | 2048 | -25% | -43% | 24% |
| 6 hours | Not copycat | 3524 | -42% | -65% | 16% |
| 24 hours | Copycat | 1857 | -21% | -69% | 15% |
| 24 hours | Not copycat | 3107 | -45% | -79% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2396 | -20% | -32% | +725% | -68% | -44% | -87% |
| skip: only … top traders still holding | 1946 | -41% | -66% | -53% | -80% | -46% | -88% |
| skip: top traders already selling | 1751 | -25% | -42% | -41% | -69% | -48% | -83% |
| skip: coin is … min old | 1112 | -5% | -10% | -14% | -26% | -18% | -51% |
| skip: market cap $… outside range | 535 | -5% | -2% | -7% | -4% | -14% | -11% |
| skip: liquidity only $… | 342 | -15% | -100% | -39% | -100% | -39% | -100% |
| skip: top traders only bought $… | 232 | -18% | -4% | -20% | -5% | -23% | -25% |
| skip: no DEX Screener price yet | 177 | - | - | - | - | - | - |
| skip: already holding it | 48 | +27% | -39% | -48% | -76% | +4% | -90% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 15 | -15% | -51% | -75% | -77% | -86% | -91% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
