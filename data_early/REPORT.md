# Paper-trading scoreboard

Updated 2026-12-10 09:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $43.99 (-56.0%) = cash $39.16 + open coins $4.83 (started $100.00)
- Closed trades: 125 | wins 31 | open 2
- Profit: -$55.44 | average win +$5.47 | average loss -$2.39
- Profit without the single best trade: -$68.08
- How trades ended: stop loss 93, take profit 31, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | -17% |
| DEBTDOG | 12-10 09:05 | $2.67 | -4% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 23:45 | DEKO | +$5.83 | take profit (+252%) |
| 12-10 00:50 | RUNES | -$1.24 | stop loss (-44%) |
| 12-10 02:05 | north | -$2.04 | stop loss (-76%) |
| 12-10 02:45 | ANI | -$1.09 | stop loss (-42%) |
| 12-10 03:05 | kim | -$1.82 | stop loss (-73%) |
| 12-10 03:40 | SHRINCSnet | +$2.77 | take profit (+122%) |
| 12-10 06:05 | Engrave | +$3.97 | take profit (+173%) |
| 12-10 04:30 | Goat | -$1.29 | stop loss (-50%) |
| 12-10 04:40 | SCAT | -$1.17 | stop loss (-45%) |
| 12-10 07:30 | QINU | -$1.50 | stop loss (-58%) |

**Alert scorecard** (5725 FOMO alerts logged, 127 bought; 2110 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5248 | -21% | -31% | 25% | +20% | -22% |
| 6 hours | 5078 | -36% | -56% | 19% | -36% | -36% |
| 24 hours | 4554 | -40% | -75% | 14% | -14% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2056 | -13% | -21% | 28% |
| 1 hour | Not trending | 3188 | -26% | -42% | 24% |
| 1 hour | Graduated | 4062 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1182 | -55% | -100% | 10% |
| 6 hours | Trending | 1997 | -29% | -45% | 20% |
| 6 hours | Not trending | 3077 | -40% | -65% | 19% |
| 6 hours | Graduated | 3942 | -27% | -41% | 23% |
| 6 hours | Still bonding | 1132 | -65% | -100% | 7% |
| 24 hours | Trending | 1788 | -34% | -67% | 16% |
| 24 hours | Not trending | 2766 | -45% | -79% | 13% |
| 24 hours | Graduated | 3553 | -34% | -64% | 16% |
| 24 hours | Still bonding | 1001 | -65% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1956 | -12% | -18% | 31% |
| 1 hour | Not copycat | 3292 | -27% | -41% | 22% |
| 6 hours | Copycat | 1902 | -25% | -42% | 25% |
| 6 hours | Not copycat | 3176 | -42% | -65% | 16% |
| 24 hours | Copycat | 1737 | -31% | -69% | 14% |
| 24 hours | Not copycat | 2817 | -46% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2110 | -19% | -33% | +833% | -70% | -59% | -86% |
| skip: only … top traders still holding | 1782 | -41% | -66% | -54% | -80% | -52% | -87% |
| skip: top traders already selling | 1573 | -25% | -43% | -41% | -70% | -50% | -82% |
| skip: coin is … min old | 1005 | -4% | -9% | -13% | -24% | -25% | -52% |
| skip: market cap $… outside range | 486 | -4% | -2% | -5% | -3% | -14% | -12% |
| skip: liquidity only $… | 302 | -8% | -100% | -42% | -100% | -46% | -100% |
| skip: top traders only bought $… | 209 | -17% | -4% | -19% | -6% | -26% | -29% |
| skip: no DEX Screener price yet | 159 | - | - | - | - | - | - |
| skip: already holding it | 46 | +33% | -38% | -47% | -77% | +12% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -80% | -89% |
| skip: already up …% since the alert | 13 | -5% | -37% | -75% | -80% | -86% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
