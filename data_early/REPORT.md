# Paper-trading scoreboard

Updated 2026-12-19 09:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $15.89 (-84.1%) = cash $14.69 + open coins $1.20 (started $100.00)
- Closed trades: 252 | wins 66 | open 1
- Profit: -$83.31 | average win +$3.96 | average loss -$1.85
- Profit without the single best trade: -$95.95
- How trades ended: stop loss 184, take profit 64, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ADINROSS | 12-19 09:10 | $2.00 | -40% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-18 20:25 | LYX | -$1.12 | stop loss (-55%) |
| 12-18 20:40 | BAWK | +$2.93 | take profit (+152%) |
| 12-18 21:00 | nima | -$1.25 | stop loss (-62%) |
| 12-18 22:05 | SLOP | -$0.96 | stop loss (-47%) |
| 12-19 01:15 | Shonen | -$1.41 | stop loss (-70%) |
| 12-19 01:50 | RATTLE | -$1.83 | stop loss (-91%) |
| 12-19 05:55 | SANTA | -$1.02 | stop loss (-50%) |
| 12-19 07:25 | TOGI | +$3.75 | take profit (+193%) |
| 12-19 08:35 | Horse | -$1.17 | stop loss (-58%) |
| 12-19 09:05 | coal | -$1.83 | stop loss (-91%) |

**Alert scorecard** (13379 FOMO alerts logged, 253 bought; 5152 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12074 | -22% | -28% | 25% | +9% | -22% |
| 6 hours | 11970 | -35% | -54% | 19% | -25% | -35% |
| 24 hours | 11548 | +232% | -72% | 14% | -24% | +238% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4656 | -12% | -18% | 28% |
| 1 hour | Not trending | 7409 | -27% | -39% | 24% |
| 1 hour | Graduated | 9374 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2696 | -60% | -100% | 10% |
| 6 hours | Trending | 4621 | -29% | -42% | 20% |
| 6 hours | Not trending | 7340 | -39% | -63% | 18% |
| 6 hours | Graduated | 9299 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2667 | -66% | -100% | 7% |
| 24 hours | Trending | 4461 | -31% | -65% | 16% |
| 24 hours | Not trending | 7078 | +398% | -78% | 13% |
| 24 hours | Graduated | 8967 | -30% | -61% | 16% |
| 24 hours | Still bonding | 2577 | +1143% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4183 | -10% | -17% | 30% |
| 1 hour | Not copycat | 7891 | -28% | -37% | 23% |
| 6 hours | Copycat | 4135 | -24% | -41% | 22% |
| 6 hours | Not copycat | 7835 | -41% | -63% | 17% |
| 24 hours | Copycat | 4030 | -33% | -67% | 12% |
| 24 hours | Not copycat | 7518 | +374% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5152 | -18% | -29% | +312% | -61% | -44% | -80% |
| skip: only … top traders still holding | 3968 | -41% | -64% | -52% | -80% | -53% | -87% |
| skip: top traders already selling | 3730 | -19% | -40% | -37% | -67% | +894% | -82% |
| skip: coin is … min old | 2347 | -5% | -9% | -15% | -24% | -27% | -49% |
| skip: market cap $… outside range | 1239 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 707 | -40% | -100% | -55% | -100% | -20% | -100% |
| skip: no DEX Screener price yet | 536 | - | - | - | - | - | - |
| skip: top traders only bought $… | 443 | -17% | -6% | -22% | -12% | -27% | -36% |
| skip: already holding it | 94 | +4% | -27% | -44% | -63% | -19% | -87% |
| skip: already up …% since the alert | 26 | -15% | -37% | -69% | -76% | -84% | -92% |
| skip: bought it recently | 25 | -1% | -34% | -45% | -63% | -66% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
