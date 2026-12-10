# Paper-trading scoreboard

Updated 2026-12-10 03:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.61 (-58.4%) = cash $29.38 + open coins $12.23 (started $100.00)
- Closed trades: 119 | wins 28 | open 4
- Profit: -$60.67 | average win +$5.72 | average loss -$2.43
- Profit without the single best trade: -$73.31
- How trades ended: stop loss 90, take profit 28, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| MADDENGIFS | 12-09 17:50 | $2.50 | +55% |
| SpiderMan | 12-10 00:15 | $2.73 | -18% |
| SHRINCSnet | 12-10 03:25 | $2.36 | +63% |
| Engrave | 12-10 03:35 | $2.36 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 13:10 | Keyhole | -$1.12 | stop loss (-43%) |
| 12-09 19:10 | 401K | -$2.21 | stop loss (-88%) |
| 12-09 23:00 | CAT | +$3.32 | take profit (+147%) |
| 12-09 22:55 | ALT | -$1.48 | stop loss (-63%) |
| 12-09 23:05 | SPATE | -$1.02 | stop loss (-41%) |
| 12-09 23:45 | DEKO | +$5.83 | take profit (+252%) |
| 12-10 00:50 | RUNES | -$1.24 | stop loss (-44%) |
| 12-10 02:05 | north | -$2.04 | stop loss (-76%) |
| 12-10 02:45 | ANI | -$1.09 | stop loss (-42%) |
| 12-10 03:05 | kim | -$1.82 | stop loss (-73%) |

**Alert scorecard** (5557 FOMO alerts logged, 123 bought; 2003 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5034 | -21% | -31% | 25% | +23% | -22% |
| 6 hours | 4823 | -37% | -56% | 19% | -36% | -37% |
| 24 hours | 4427 | -40% | -75% | 14% | -11% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1980 | -14% | -22% | 28% |
| 1 hour | Not trending | 3050 | -26% | -42% | 23% |
| 1 hour | Graduated | 3903 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1127 | -55% | -100% | 10% |
| 6 hours | Trending | 1882 | -31% | -46% | 19% |
| 6 hours | Not trending | 2937 | -40% | -65% | 18% |
| 6 hours | Graduated | 3744 | -27% | -41% | 22% |
| 6 hours | Still bonding | 1075 | -68% | -100% | 7% |
| 24 hours | Trending | 1760 | -33% | -68% | 15% |
| 24 hours | Not trending | 2667 | -45% | -79% | 13% |
| 24 hours | Graduated | 3468 | -34% | -64% | 16% |
| 24 hours | Still bonding | 959 | -64% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1882 | -12% | -18% | 31% |
| 1 hour | Not copycat | 3152 | -27% | -41% | 22% |
| 6 hours | Copycat | 1819 | -25% | -41% | 24% |
| 6 hours | Not copycat | 3004 | -44% | -66% | 16% |
| 24 hours | Copycat | 1688 | -30% | -68% | 14% |
| 24 hours | Not copycat | 2739 | -46% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2003 | -18% | -34% | +865% | -72% | -58% | -85% |
| skip: only … top traders still holding | 1742 | -41% | -67% | -53% | -80% | -52% | -88% |
| skip: top traders already selling | 1511 | -24% | -43% | -41% | -69% | -50% | -83% |
| skip: coin is … min old | 984 | -6% | -10% | -15% | -25% | -25% | -52% |
| skip: market cap $… outside range | 473 | -4% | -1% | -5% | -3% | -15% | -12% |
| skip: liquidity only $… | 289 | -6% | -100% | -54% | -100% | -44% | -100% |
| skip: top traders only bought $… | 198 | -18% | -4% | -17% | -5% | -26% | -30% |
| skip: no DEX Screener price yet | 158 | - | - | - | - | - | - |
| skip: already holding it | 44 | +35% | -30% | -47% | -77% | +14% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 12 | -2% | -51% | -75% | -80% | -85% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
