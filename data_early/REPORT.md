# Paper-trading scoreboard

Updated 2026-12-10 17:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $42.56 (-57.4%) = cash $39.24 + open coins $3.32 (started $100.00)
- Closed trades: 129 | wins 32 | open 1
- Profit: -$58.03 | average win +$5.39 | average loss -$2.38
- Profit without the single best trade: -$70.67
- How trades ended: stop loss 96, take profit 32, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | +22% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 03:05 | kim | -$1.82 | stop loss (-73%) |
| 12-10 03:40 | SHRINCSnet | +$2.77 | take profit (+122%) |
| 12-10 06:05 | Engrave | +$3.97 | take profit (+173%) |
| 12-10 04:30 | Goat | -$1.29 | stop loss (-50%) |
| 12-10 04:40 | SCAT | -$1.17 | stop loss (-45%) |
| 12-10 07:30 | QINU | -$1.50 | stop loss (-58%) |
| 12-10 09:15 | DEBTDOG | -$2.33 | stop loss (-87%) |
| 12-10 15:40 | LHASO | -$1.33 | stop loss (-52%) |
| 12-10 16:15 | PUMPFILES | -$2.07 | stop loss (-84%) |
| 12-10 16:35 | bob | +$3.14 | take profit (+140%) |

**Alert scorecard** (5957 FOMO alerts logged, 130 bought; 2226 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5442 | -21% | -31% | 25% | +18% | -22% |
| 6 hours | 5315 | -35% | -56% | 19% | -36% | -35% |
| 24 hours | 4719 | -36% | -74% | 14% | -15% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2126 | -14% | -21% | 28% |
| 1 hour | Not trending | 3312 | -26% | -41% | 24% |
| 1 hour | Graduated | 4195 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1243 | -55% | -100% | 10% |
| 6 hours | Trending | 2085 | -29% | -44% | 20% |
| 6 hours | Not trending | 3226 | -40% | -64% | 19% |
| 6 hours | Graduated | 4117 | -27% | -41% | 23% |
| 6 hours | Still bonding | 1194 | -63% | -100% | 8% |
| 24 hours | Trending | 1847 | -27% | -67% | 16% |
| 24 hours | Not trending | 2868 | -42% | -79% | 14% |
| 24 hours | Graduated | 3671 | -28% | -63% | 17% |
| 24 hours | Still bonding | 1044 | -65% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2012 | -11% | -18% | 31% |
| 1 hour | Not copycat | 3430 | -27% | -41% | 22% |
| 6 hours | Copycat | 1977 | -24% | -42% | 25% |
| 6 hours | Not copycat | 3338 | -42% | -65% | 16% |
| 24 hours | Copycat | 1788 | -21% | -69% | 14% |
| 24 hours | Not copycat | 2931 | -46% | -79% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2226 | -19% | -32% | +774% | -69% | -44% | -86% |
| skip: only … top traders still holding | 1867 | -41% | -66% | -53% | -79% | -45% | -87% |
| skip: top traders already selling | 1618 | -25% | -43% | -42% | -70% | -47% | -82% |
| skip: coin is … min old | 1043 | -4% | -9% | -13% | -24% | -18% | -52% |
| skip: market cap $… outside range | 516 | -4% | -2% | -6% | -3% | -15% | -12% |
| skip: liquidity only $… | 317 | -9% | -100% | -36% | -100% | -48% | -100% |
| skip: top traders only bought $… | 220 | -18% | -4% | -19% | -5% | -25% | -27% |
| skip: no DEX Screener price yet | 163 | - | - | - | - | - | - |
| skip: already holding it | 47 | +29% | -40% | -47% | -77% | +12% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -80% | -89% |
| skip: already up …% since the alert | 13 | -5% | -37% | -75% | -77% | -86% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
