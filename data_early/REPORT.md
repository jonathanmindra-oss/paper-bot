# Paper-trading scoreboard

Updated 2026-12-10 18:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.24 (-58.8%) = cash $36.64 + open coins $4.60 (started $100.00)
- Closed trades: 131 | wins 32 | open 1
- Profit: -$60.63 | average win +$5.39 | average loss -$2.36
- Profit without the single best trade: -$73.27
- How trades ended: stop loss 98, take profit 32, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | +69% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 06:05 | Engrave | +$3.97 | take profit (+173%) |
| 12-10 04:30 | Goat | -$1.29 | stop loss (-50%) |
| 12-10 04:40 | SCAT | -$1.17 | stop loss (-45%) |
| 12-10 07:30 | QINU | -$1.50 | stop loss (-58%) |
| 12-10 09:15 | DEBTDOG | -$2.33 | stop loss (-87%) |
| 12-10 15:40 | LHASO | -$1.33 | stop loss (-52%) |
| 12-10 16:15 | PUMPFILES | -$2.07 | stop loss (-84%) |
| 12-10 16:35 | bob | +$3.14 | take profit (+140%) |
| 12-10 17:50 | Satoimo | -$1.16 | stop loss (-45%) |
| 12-10 18:10 | ALPHABET | -$1.44 | stop loss (-58%) |

**Alert scorecard** (6025 FOMO alerts logged, 132 bought; 2248 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5495 | -21% | -31% | 25% | +25% | -22% |
| 6 hours | 5344 | -35% | -56% | 19% | -36% | -35% |
| 24 hours | 4755 | -36% | -75% | 14% | -14% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2149 | -13% | -21% | 28% |
| 1 hour | Not trending | 3342 | -26% | -41% | 24% |
| 1 hour | Graduated | 4238 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1253 | -55% | -100% | 10% |
| 6 hours | Trending | 2088 | -29% | -44% | 20% |
| 6 hours | Not trending | 3252 | -40% | -64% | 19% |
| 6 hours | Graduated | 4127 | -27% | -41% | 23% |
| 6 hours | Still bonding | 1213 | -63% | -100% | 8% |
| 24 hours | Trending | 1856 | -28% | -67% | 16% |
| 24 hours | Not trending | 2895 | -42% | -79% | 14% |
| 24 hours | Graduated | 3696 | -28% | -63% | 17% |
| 24 hours | Still bonding | 1055 | -65% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2031 | -11% | -18% | 31% |
| 1 hour | Not copycat | 3464 | -27% | -41% | 22% |
| 6 hours | Copycat | 1986 | -24% | -42% | 25% |
| 6 hours | Not copycat | 3358 | -42% | -65% | 16% |
| 24 hours | Copycat | 1801 | -21% | -69% | 14% |
| 24 hours | Not copycat | 2954 | -46% | -79% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2248 | -19% | -32% | +770% | -69% | -45% | -87% |
| skip: only … top traders still holding | 1878 | -41% | -66% | -53% | -79% | -46% | -87% |
| skip: top traders already selling | 1636 | -25% | -43% | -42% | -70% | -47% | -82% |
| skip: coin is … min old | 1059 | -4% | -9% | -13% | -25% | -18% | -52% |
| skip: market cap $… outside range | 525 | -4% | -2% | -6% | -3% | -14% | -12% |
| skip: liquidity only $… | 323 | -10% | -100% | -37% | -100% | -46% | -100% |
| skip: top traders only bought $… | 223 | -18% | -4% | -19% | -5% | -25% | -27% |
| skip: no DEX Screener price yet | 166 | - | - | - | - | - | - |
| skip: already holding it | 47 | +29% | -40% | -47% | -77% | +12% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -80% | -89% |
| skip: already up …% since the alert | 13 | -5% | -37% | -75% | -77% | -86% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
