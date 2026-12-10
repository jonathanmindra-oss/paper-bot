# Paper-trading scoreboard

Updated 2026-12-10 02:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $43.11 (-56.9%) = cash $34.48 + open coins $8.63 (started $100.00)
- Closed trades: 117 | wins 28 | open 3
- Profit: -$57.76 | average win +$5.72 | average loss -$2.45
- Profit without the single best trade: -$70.40
- How trades ended: stop loss 88, take profit 28, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| MADDENGIFS | 12-09 17:50 | $2.50 | +61% |
| SpiderMan | 12-10 00:15 | $2.73 | -22% |
| ANI | 12-10 02:40 | $2.53 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 08:35 | ASAMI | -$1.31 | stop loss (-47%) |
| 12-09 08:55 | Gilbert | -$1.58 | stop loss (-58%) |
| 12-09 13:10 | Keyhole | -$1.12 | stop loss (-43%) |
| 12-09 19:10 | 401K | -$2.21 | stop loss (-88%) |
| 12-09 23:00 | CAT | +$3.32 | take profit (+147%) |
| 12-09 22:55 | ALT | -$1.48 | stop loss (-63%) |
| 12-09 23:05 | SPATE | -$1.02 | stop loss (-41%) |
| 12-09 23:45 | DEKO | +$5.83 | take profit (+252%) |
| 12-10 00:50 | RUNES | -$1.24 | stop loss (-44%) |
| 12-10 02:05 | north | -$2.04 | stop loss (-76%) |

**Alert scorecard** (5495 FOMO alerts logged, 120 bought; 1991 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4993 | -21% | -32% | 25% | +24% | -22% |
| 6 hours | 4808 | -37% | -56% | 19% | -36% | -37% |
| 24 hours | 4407 | -40% | -75% | 14% | -11% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1963 | -14% | -22% | 28% |
| 1 hour | Not trending | 3026 | -26% | -43% | 23% |
| 1 hour | Graduated | 3868 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1121 | -55% | -100% | 10% |
| 6 hours | Trending | 1876 | -31% | -46% | 19% |
| 6 hours | Not trending | 2928 | -40% | -65% | 18% |
| 6 hours | Graduated | 3734 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1070 | -68% | -100% | 7% |
| 24 hours | Trending | 1752 | -33% | -67% | 15% |
| 24 hours | Not trending | 2655 | -45% | -79% | 13% |
| 24 hours | Graduated | 3450 | -33% | -64% | 16% |
| 24 hours | Still bonding | 957 | -64% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1870 | -12% | -18% | 31% |
| 1 hour | Not copycat | 3123 | -27% | -42% | 22% |
| 6 hours | Copycat | 1813 | -25% | -41% | 24% |
| 6 hours | Not copycat | 2995 | -44% | -66% | 16% |
| 24 hours | Copycat | 1673 | -30% | -68% | 14% |
| 24 hours | Not copycat | 2734 | -46% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1991 | -19% | -34% | +869% | -72% | -59% | -85% |
| skip: only … top traders still holding | 1730 | -41% | -67% | -53% | -80% | -52% | -88% |
| skip: top traders already selling | 1495 | -24% | -43% | -41% | -69% | -50% | -83% |
| skip: coin is … min old | 965 | -6% | -10% | -15% | -26% | -25% | -52% |
| skip: market cap $… outside range | 471 | -4% | -1% | -5% | -3% | -15% | -12% |
| skip: liquidity only $… | 284 | -5% | -100% | -53% | -100% | -44% | -100% |
| skip: top traders only bought $… | 194 | -17% | -4% | -17% | -5% | -26% | -30% |
| skip: no DEX Screener price yet | 158 | - | - | - | - | - | - |
| skip: already holding it | 44 | +35% | -30% | -47% | -77% | +14% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -80% | -85% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
