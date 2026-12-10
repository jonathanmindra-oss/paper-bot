# Paper-trading scoreboard

Updated 2026-12-10 20:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $38.38 (-61.6%) = cash $35.49 + open coins $2.89 (started $100.00)
- Closed trades: 132 | wins 32 | open 1
- Profit: -$61.78 | average win +$5.39 | average loss -$2.34
- Profit without the single best trade: -$74.42
- How trades ended: stop loss 99, take profit 32, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | +6% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 04:30 | Goat | -$1.29 | stop loss (-50%) |
| 12-10 04:40 | SCAT | -$1.17 | stop loss (-45%) |
| 12-10 07:30 | QINU | -$1.50 | stop loss (-58%) |
| 12-10 09:15 | DEBTDOG | -$2.33 | stop loss (-87%) |
| 12-10 15:40 | LHASO | -$1.33 | stop loss (-52%) |
| 12-10 16:15 | PUMPFILES | -$2.07 | stop loss (-84%) |
| 12-10 16:35 | bob | +$3.14 | take profit (+140%) |
| 12-10 17:50 | Satoimo | -$1.16 | stop loss (-45%) |
| 12-10 18:10 | ALPHABET | -$1.44 | stop loss (-58%) |
| 12-10 18:50 | ABTC | -$1.15 | stop loss (-48%) |

**Alert scorecard** (6111 FOMO alerts logged, 133 bought; 2314 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5595 | -21% | -31% | 25% | +24% | -22% |
| 6 hours | 5407 | -36% | -56% | 19% | -36% | -36% |
| 24 hours | 4808 | -36% | -75% | 14% | -14% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2189 | -13% | -21% | 28% |
| 1 hour | Not trending | 3402 | -26% | -41% | 24% |
| 1 hour | Graduated | 4322 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1269 | -56% | -100% | 10% |
| 6 hours | Trending | 2111 | -29% | -44% | 20% |
| 6 hours | Not trending | 3292 | -40% | -64% | 19% |
| 6 hours | Graduated | 4172 | -27% | -41% | 22% |
| 6 hours | Still bonding | 1231 | -63% | -100% | 8% |
| 24 hours | Trending | 1876 | -28% | -67% | 16% |
| 24 hours | Not trending | 2928 | -42% | -79% | 14% |
| 24 hours | Graduated | 3734 | -28% | -63% | 17% |
| 24 hours | Still bonding | 1070 | -65% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2050 | -11% | -18% | 31% |
| 1 hour | Not copycat | 3545 | -27% | -41% | 22% |
| 6 hours | Copycat | 2006 | -25% | -42% | 25% |
| 6 hours | Not copycat | 3401 | -42% | -65% | 16% |
| 24 hours | Copycat | 1813 | -21% | -69% | 14% |
| 24 hours | Not copycat | 2995 | -46% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2314 | -19% | -31% | +754% | -69% | -45% | -87% |
| skip: only … top traders still holding | 1896 | -41% | -66% | -53% | -80% | -46% | -87% |
| skip: top traders already selling | 1667 | -24% | -41% | -42% | -70% | -47% | -82% |
| skip: coin is … min old | 1079 | -5% | -10% | -14% | -25% | -18% | -52% |
| skip: market cap $… outside range | 530 | -4% | -2% | -6% | -4% | -14% | -12% |
| skip: liquidity only $… | 326 | -12% | -100% | -38% | -100% | -47% | -100% |
| skip: top traders only bought $… | 227 | -18% | -4% | -18% | -5% | -24% | -27% |
| skip: no DEX Screener price yet | 168 | - | - | - | - | - | - |
| skip: already holding it | 47 | +29% | -40% | -47% | -77% | +9% | -90% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -80% | -89% |
| skip: already up …% since the alert | 14 | -11% | -44% | -75% | -77% | -86% | -91% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
