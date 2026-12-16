# Paper-trading scoreboard

Updated 2026-12-16 08:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $43.10 (-56.9%) = cash $35.48 + open coins $7.62 (started $100.00)
- Closed trades: 207 | wins 58 | open 2
- Profit: -$58.32 | average win +$4.17 | average loss -$2.01
- Profit without the single best trade: -$70.96
- How trades ended: stop loss 148, take profit 57, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +32% |
| ODALL | 12-15 21:10 | $3.02 | +15% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-15 18:10 | BROK | -$1.42 | stop loss (-44%) |
| 12-15 19:15 | DMR | -$1.29 | stop loss (-41%) |
| 12-15 21:55 | JokeBear | -$1.31 | stop loss (-42%) |
| 12-15 23:05 | Pigger | -$1.42 | stop loss (-47%) |
| 12-16 01:10 | OMNI | -$1.50 | stop loss (-52%) |
| 12-16 01:15 | ANIMAKER | -$1.58 | stop loss (-55%) |
| 12-16 02:25 | MIMI | -$2.45 | stop loss (-92%) |
| 12-16 04:30 | WET | -$1.53 | stop loss (-60%) |
| 12-16 07:05 | Miipʉvʉchi | +$2.38 | take profit (+102%) |
| 12-16 07:25 | YAPP | -$1.18 | stop loss (-45%) |

**Alert scorecard** (10956 FOMO alerts logged, 209 bought; 3986 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9792 | -21% | -28% | 26% | +16% | -21% |
| 6 hours | 9557 | -35% | -55% | 19% | -24% | -35% |
| 24 hours | 8973 | +306% | -74% | 14% | -30% | +313% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3866 | -12% | -18% | 29% |
| 1 hour | Not trending | 5917 | -27% | -40% | 24% |
| 1 hour | Graduated | 7584 | -9% | -16% | 30% |
| 1 hour | Still bonding | 2204 | -60% | -100% | 10% |
| 6 hours | Trending | 3770 | -29% | -44% | 20% |
| 6 hours | Not trending | 5778 | -39% | -64% | 18% |
| 6 hours | Graduated | 7378 | -26% | -40% | 22% |
| 6 hours | Still bonding | 2175 | -65% | -100% | 8% |
| 24 hours | Trending | 3503 | -36% | -66% | 15% |
| 24 hours | Not trending | 5461 | +526% | -79% | 13% |
| 24 hours | Graduated | 6888 | -33% | -63% | 16% |
| 24 hours | Still bonding | 2081 | +1428% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3498 | -7% | -15% | 31% |
| 1 hour | Not copycat | 6294 | -28% | -39% | 23% |
| 6 hours | Copycat | 3381 | -21% | -40% | 23% |
| 6 hours | Not copycat | 6176 | -43% | -65% | 17% |
| 24 hours | Copycat | 3128 | -33% | -69% | 12% |
| 24 hours | Not copycat | 5845 | +488% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3986 | -19% | -32% | +405% | -66% | -45% | -83% |
| skip: only … top traders still holding | 3223 | -42% | -65% | -53% | -80% | -54% | -87% |
| skip: top traders already selling | 3057 | -16% | -39% | -36% | -68% | +1160% | -82% |
| skip: coin is … min old | 1874 | -5% | -9% | -17% | -26% | -27% | -52% |
| skip: market cap $… outside range | 1054 | -5% | -2% | -9% | -6% | -10% | -16% |
| skip: liquidity only $… | 559 | -34% | -100% | -53% | -100% | -52% | -100% |
| skip: no DEX Screener price yet | 480 | - | - | - | - | - | - |
| skip: top traders only bought $… | 366 | -22% | -6% | -24% | -11% | -31% | -32% |
| skip: already holding it | 79 | +10% | -25% | -44% | -67% | -15% | -89% |
| skip: already up …% since the alert | 22 | -11% | -37% | -73% | -79% | -88% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -72% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | - | - |

## Coinbase trend rules

- Not started yet.
