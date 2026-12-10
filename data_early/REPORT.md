# Paper-trading scoreboard

Updated 2026-12-10 04:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $42.27 (-57.7%) = cash $30.69 + open coins $11.58 (started $100.00)
- Closed trades: 121 | wins 29 | open 4
- Profit: -$59.19 | average win +$5.62 | average loss -$2.42
- Profit without the single best trade: -$71.83
- How trades ended: stop loss 91, take profit 29, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| MADDENGIFS | 12-09 17:50 | $2.50 | +72% |
| SpiderMan | 12-10 00:15 | $2.73 | -23% |
| Engrave | 12-10 03:35 | $2.36 | +49% |
| SCAT | 12-10 04:10 | $2.53 | -32% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 23:00 | CAT | +$3.32 | take profit (+147%) |
| 12-09 22:55 | ALT | -$1.48 | stop loss (-63%) |
| 12-09 23:05 | SPATE | -$1.02 | stop loss (-41%) |
| 12-09 23:45 | DEKO | +$5.83 | take profit (+252%) |
| 12-10 00:50 | RUNES | -$1.24 | stop loss (-44%) |
| 12-10 02:05 | north | -$2.04 | stop loss (-76%) |
| 12-10 02:45 | ANI | -$1.09 | stop loss (-42%) |
| 12-10 03:05 | kim | -$1.82 | stop loss (-73%) |
| 12-10 03:40 | SHRINCSnet | +$2.77 | take profit (+122%) |
| 12-10 04:30 | Goat | -$1.29 | stop loss (-50%) |

**Alert scorecard** (5606 FOMO alerts logged, 125 bought; 2029 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5095 | -21% | -31% | 25% | +21% | -22% |
| 6 hours | 4864 | -37% | -56% | 19% | -36% | -37% |
| 24 hours | 4448 | -40% | -75% | 14% | -11% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2001 | -13% | -21% | 28% |
| 1 hour | Not trending | 3090 | -26% | -41% | 24% |
| 1 hour | Graduated | 3951 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1140 | -54% | -100% | 10% |
| 6 hours | Trending | 1897 | -31% | -45% | 20% |
| 6 hours | Not trending | 2963 | -40% | -65% | 18% |
| 6 hours | Graduated | 3772 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1088 | -68% | -100% | 6% |
| 24 hours | Trending | 1766 | -34% | -67% | 15% |
| 24 hours | Not trending | 2682 | -45% | -79% | 13% |
| 24 hours | Graduated | 3483 | -34% | -64% | 16% |
| 24 hours | Still bonding | 965 | -64% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1906 | -11% | -18% | 31% |
| 1 hour | Not copycat | 3189 | -26% | -41% | 22% |
| 6 hours | Copycat | 1836 | -25% | -42% | 24% |
| 6 hours | Not copycat | 3028 | -44% | -66% | 16% |
| 24 hours | Copycat | 1695 | -31% | -68% | 14% |
| 24 hours | Not copycat | 2753 | -46% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2029 | -18% | -34% | +854% | -72% | -58% | -85% |
| skip: only … top traders still holding | 1746 | -41% | -66% | -54% | -80% | -52% | -88% |
| skip: top traders already selling | 1530 | -25% | -43% | -41% | -70% | -50% | -83% |
| skip: coin is … min old | 990 | -4% | -9% | -15% | -25% | -25% | -52% |
| skip: market cap $… outside range | 480 | -4% | -1% | -5% | -3% | -15% | -12% |
| skip: liquidity only $… | 294 | -5% | -100% | -54% | -100% | -45% | -100% |
| skip: top traders only bought $… | 203 | -18% | -5% | -17% | -5% | -26% | -30% |
| skip: no DEX Screener price yet | 158 | - | - | - | - | - | - |
| skip: already holding it | 45 | +35% | -30% | -47% | -77% | +14% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 12 | -5% | -44% | -75% | -80% | -86% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
