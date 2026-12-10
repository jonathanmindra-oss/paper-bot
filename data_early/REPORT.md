# Paper-trading scoreboard

Updated 2026-12-10 01:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $44.44 (-55.6%) = cash $39.05 + open coins $5.39 (started $100.00)
- Closed trades: 116 | wins 28 | open 2
- Profit: -$55.72 | average win +$5.72 | average loss -$2.45
- Profit without the single best trade: -$68.36
- How trades ended: stop loss 87, take profit 28, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| MADDENGIFS | 12-09 17:50 | $2.50 | +30% |
| SpiderMan | 12-10 00:15 | $2.73 | -21% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 08:20 | ASAMI | -$1.40 | stop loss (-52%) |
| 12-09 08:35 | ASAMI | -$1.31 | stop loss (-47%) |
| 12-09 08:55 | Gilbert | -$1.58 | stop loss (-58%) |
| 12-09 13:10 | Keyhole | -$1.12 | stop loss (-43%) |
| 12-09 19:10 | 401K | -$2.21 | stop loss (-88%) |
| 12-09 23:00 | CAT | +$3.32 | take profit (+147%) |
| 12-09 22:55 | ALT | -$1.48 | stop loss (-63%) |
| 12-09 23:05 | SPATE | -$1.02 | stop loss (-41%) |
| 12-09 23:45 | DEKO | +$5.83 | take profit (+252%) |
| 12-10 00:50 | RUNES | -$1.24 | stop loss (-44%) |

**Alert scorecard** (5429 FOMO alerts logged, 118 bought; 1957 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4926 | -21% | -32% | 25% | +24% | -23% |
| 6 hours | 4782 | -36% | -56% | 19% | -36% | -36% |
| 24 hours | 4353 | -40% | -74% | 14% | -10% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1928 | -14% | -22% | 27% |
| 1 hour | Not trending | 2994 | -26% | -43% | 23% |
| 1 hour | Graduated | 3810 | -11% | -19% | 29% |
| 1 hour | Still bonding | 1112 | -56% | -100% | 9% |
| 6 hours | Trending | 1864 | -31% | -45% | 19% |
| 6 hours | Not trending | 2914 | -40% | -65% | 19% |
| 6 hours | Graduated | 3716 | -27% | -42% | 22% |
| 6 hours | Still bonding | 1062 | -68% | -100% | 7% |
| 24 hours | Trending | 1729 | -33% | -67% | 16% |
| 24 hours | Not trending | 2624 | -44% | -79% | 13% |
| 24 hours | Graduated | 3405 | -33% | -63% | 16% |
| 24 hours | Still bonding | 948 | -63% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1841 | -12% | -18% | 31% |
| 1 hour | Not copycat | 3085 | -27% | -43% | 21% |
| 6 hours | Copycat | 1806 | -25% | -41% | 24% |
| 6 hours | Not copycat | 2976 | -44% | -66% | 16% |
| 24 hours | Copycat | 1664 | -30% | -68% | 14% |
| 24 hours | Not copycat | 2689 | -46% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1957 | -19% | -35% | +876% | -71% | -59% | -86% |
| skip: only … top traders still holding | 1726 | -42% | -66% | -53% | -80% | -52% | -88% |
| skip: top traders already selling | 1474 | -25% | -43% | -41% | -69% | -49% | -82% |
| skip: coin is … min old | 938 | -6% | -10% | -15% | -25% | -25% | -52% |
| skip: market cap $… outside range | 469 | -4% | -1% | -5% | -3% | -15% | -12% |
| skip: liquidity only $… | 282 | -6% | -100% | -53% | -100% | -45% | -100% |
| skip: top traders only bought $… | 187 | -16% | -4% | -17% | -5% | -26% | -30% |
| skip: no DEX Screener price yet | 157 | - | - | - | - | - | - |
| skip: already holding it | 44 | +38% | -30% | -47% | -77% | +14% | -89% |
| skip: bought it recently | 17 | -12% | -37% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -80% | -86% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
