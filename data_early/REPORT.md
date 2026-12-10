# Paper-trading scoreboard

Updated 2026-12-10 00:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $44.42 (-55.6%) = cash $37.56 + open coins $6.86 (started $100.00)
- Closed trades: 115 | wins 28 | open 3
- Profit: -$54.48 | average win +$5.72 | average loss -$2.47
- Profit without the single best trade: -$67.12
- How trades ended: stop loss 86, take profit 28, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| MADDENGIFS | 12-09 17:50 | $2.50 | +12% |
| SpiderMan | 12-10 00:15 | $2.73 | -16% |
| RUNES | 12-10 00:35 | $2.73 | -34% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 08:20 | W&K | +$3.50 | take profit (+134%) |
| 12-09 08:20 | ASAMI | -$1.40 | stop loss (-52%) |
| 12-09 08:35 | ASAMI | -$1.31 | stop loss (-47%) |
| 12-09 08:55 | Gilbert | -$1.58 | stop loss (-58%) |
| 12-09 13:10 | Keyhole | -$1.12 | stop loss (-43%) |
| 12-09 19:10 | 401K | -$2.21 | stop loss (-88%) |
| 12-09 23:00 | CAT | +$3.32 | take profit (+147%) |
| 12-09 22:55 | ALT | -$1.48 | stop loss (-63%) |
| 12-09 23:05 | SPATE | -$1.02 | stop loss (-41%) |
| 12-09 23:45 | DEKO | +$5.83 | take profit (+252%) |

**Alert scorecard** (5397 FOMO alerts logged, 118 bought; 1949 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4912 | -21% | -32% | 25% | +25% | -22% |
| 6 hours | 4765 | -36% | -56% | 19% | -35% | -36% |
| 24 hours | 4327 | -39% | -74% | 14% | -10% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1921 | -14% | -22% | 28% |
| 1 hour | Not trending | 2987 | -26% | -43% | 23% |
| 1 hour | Graduated | 3802 | -11% | -19% | 30% |
| 1 hour | Still bonding | 1106 | -56% | -100% | 9% |
| 6 hours | Trending | 1859 | -31% | -45% | 19% |
| 6 hours | Not trending | 2902 | -40% | -65% | 19% |
| 6 hours | Graduated | 3702 | -27% | -41% | 23% |
| 6 hours | Still bonding | 1059 | -68% | -100% | 7% |
| 24 hours | Trending | 1717 | -33% | -67% | 16% |
| 24 hours | Not trending | 2610 | -44% | -79% | 13% |
| 24 hours | Graduated | 3379 | -33% | -63% | 16% |
| 24 hours | Still bonding | 948 | -63% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1841 | -12% | -18% | 31% |
| 1 hour | Not copycat | 3071 | -27% | -43% | 22% |
| 6 hours | Copycat | 1802 | -25% | -41% | 24% |
| 6 hours | Not copycat | 2963 | -43% | -66% | 16% |
| 24 hours | Copycat | 1658 | -30% | -67% | 14% |
| 24 hours | Not copycat | 2669 | -45% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1949 | -20% | -35% | +881% | -71% | -59% | -86% |
| skip: only … top traders still holding | 1723 | -41% | -66% | -53% | -80% | -52% | -88% |
| skip: top traders already selling | 1454 | -25% | -43% | -41% | -69% | -49% | -82% |
| skip: coin is … min old | 935 | -6% | -10% | -15% | -25% | -25% | -52% |
| skip: market cap $… outside range | 468 | -4% | -1% | -5% | -3% | -15% | -12% |
| skip: liquidity only $… | 281 | -5% | -100% | -53% | -100% | -45% | -100% |
| skip: top traders only bought $… | 186 | -16% | -4% | -18% | -5% | -26% | -32% |
| skip: no DEX Screener price yet | 155 | - | - | - | - | - | - |
| skip: already holding it | 44 | +38% | -30% | -46% | -76% | +14% | -89% |
| skip: bought it recently | 16 | -10% | -44% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -80% | -86% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
