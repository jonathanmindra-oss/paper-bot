# Paper-trading scoreboard

Updated 2026-12-10 09:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.67 (-58.3%) = cash $39.50 + open coins $2.17 (started $100.00)
- Closed trades: 126 | wins 31 | open 1
- Profit: -$57.77 | average win +$5.47 | average loss -$2.39
- Profit without the single best trade: -$70.41
- How trades ended: stop loss 94, take profit 31, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | -20% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 00:50 | RUNES | -$1.24 | stop loss (-44%) |
| 12-10 02:05 | north | -$2.04 | stop loss (-76%) |
| 12-10 02:45 | ANI | -$1.09 | stop loss (-42%) |
| 12-10 03:05 | kim | -$1.82 | stop loss (-73%) |
| 12-10 03:40 | SHRINCSnet | +$2.77 | take profit (+122%) |
| 12-10 06:05 | Engrave | +$3.97 | take profit (+173%) |
| 12-10 04:30 | Goat | -$1.29 | stop loss (-50%) |
| 12-10 04:40 | SCAT | -$1.17 | stop loss (-45%) |
| 12-10 07:30 | QINU | -$1.50 | stop loss (-58%) |
| 12-10 09:15 | DEBTDOG | -$2.33 | stop loss (-87%) |

**Alert scorecard** (5745 FOMO alerts logged, 127 bought; 2120 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5255 | -21% | -31% | 25% | +20% | -22% |
| 6 hours | 5104 | -35% | -56% | 19% | -36% | -35% |
| 24 hours | 4564 | -40% | -75% | 14% | -14% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2061 | -13% | -21% | 28% |
| 1 hour | Not trending | 3190 | -26% | -42% | 24% |
| 1 hour | Graduated | 4066 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1185 | -55% | -100% | 10% |
| 6 hours | Trending | 2006 | -28% | -45% | 20% |
| 6 hours | Not trending | 3094 | -40% | -65% | 19% |
| 6 hours | Graduated | 3959 | -27% | -41% | 23% |
| 6 hours | Still bonding | 1141 | -64% | -100% | 8% |
| 24 hours | Trending | 1790 | -34% | -67% | 16% |
| 24 hours | Not trending | 2774 | -45% | -79% | 13% |
| 24 hours | Graduated | 3557 | -34% | -64% | 16% |
| 24 hours | Still bonding | 1007 | -64% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1961 | -12% | -18% | 31% |
| 1 hour | Not copycat | 3294 | -27% | -41% | 22% |
| 6 hours | Copycat | 1909 | -24% | -42% | 25% |
| 6 hours | Not copycat | 3195 | -42% | -65% | 16% |
| 24 hours | Copycat | 1738 | -31% | -69% | 14% |
| 24 hours | Not copycat | 2826 | -46% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2120 | -19% | -33% | +824% | -70% | -59% | -86% |
| skip: only … top traders still holding | 1790 | -41% | -66% | -54% | -80% | -52% | -87% |
| skip: top traders already selling | 1578 | -25% | -43% | -41% | -70% | -50% | -82% |
| skip: coin is … min old | 1010 | -4% | -9% | -13% | -24% | -25% | -52% |
| skip: market cap $… outside range | 487 | -4% | -2% | -5% | -3% | -14% | -12% |
| skip: liquidity only $… | 302 | -7% | -100% | -38% | -100% | -47% | -100% |
| skip: top traders only bought $… | 210 | -17% | -4% | -19% | -6% | -26% | -29% |
| skip: no DEX Screener price yet | 159 | - | - | - | - | - | - |
| skip: already holding it | 46 | +33% | -38% | -47% | -77% | +12% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -80% | -89% |
| skip: already up …% since the alert | 13 | -5% | -37% | -75% | -79% | -86% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
