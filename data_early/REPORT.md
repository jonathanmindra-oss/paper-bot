# Paper-trading scoreboard

Updated 2026-12-16 06:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $42.02 (-58.0%) = cash $31.85 + open coins $10.17 (started $100.00)
- Closed trades: 205 | wins 57 | open 3
- Profit: -$59.52 | average win +$4.20 | average loss -$2.02
- Profit without the single best trade: -$72.16
- How trades ended: stop loss 147, take profit 56, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +34% |
| ODALL | 12-15 21:10 | $3.02 | +18% |
| Miipʉvʉchi | 12-16 06:55 | $2.43 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-15 13:30 | KESTREL | +$3.85 | take profit (+148%) |
| 12-15 17:30 | SMALLFRY | +$4.39 | take profit (+156%) |
| 12-15 18:10 | BROK | -$1.42 | stop loss (-44%) |
| 12-15 19:15 | DMR | -$1.29 | stop loss (-41%) |
| 12-15 21:55 | JokeBear | -$1.31 | stop loss (-42%) |
| 12-15 23:05 | Pigger | -$1.42 | stop loss (-47%) |
| 12-16 01:10 | OMNI | -$1.50 | stop loss (-52%) |
| 12-16 01:15 | ANIMAKER | -$1.58 | stop loss (-55%) |
| 12-16 02:25 | MIMI | -$2.45 | stop loss (-92%) |
| 12-16 04:30 | WET | -$1.53 | stop loss (-60%) |

**Alert scorecard** (10896 FOMO alerts logged, 208 bought; 3971 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9730 | -21% | -28% | 26% | +15% | -21% |
| 6 hours | 9515 | -35% | -55% | 19% | -23% | -35% |
| 24 hours | 8951 | +307% | -74% | 14% | -30% | +314% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3846 | -12% | -18% | 29% |
| 1 hour | Not trending | 5875 | -27% | -40% | 24% |
| 1 hour | Graduated | 7535 | -9% | -16% | 30% |
| 1 hour | Still bonding | 2191 | -60% | -100% | 10% |
| 6 hours | Trending | 3752 | -29% | -44% | 20% |
| 6 hours | Not trending | 5754 | -39% | -64% | 18% |
| 6 hours | Graduated | 7338 | -26% | -40% | 22% |
| 6 hours | Still bonding | 2173 | -65% | -100% | 8% |
| 24 hours | Trending | 3499 | -36% | -67% | 15% |
| 24 hours | Not trending | 5443 | +528% | -79% | 13% |
| 24 hours | Graduated | 6875 | -33% | -63% | 16% |
| 24 hours | Still bonding | 2072 | +1435% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3466 | -7% | -15% | 31% |
| 1 hour | Not copycat | 6264 | -28% | -39% | 23% |
| 6 hours | Copycat | 3364 | -21% | -40% | 23% |
| 6 hours | Not copycat | 6151 | -43% | -65% | 17% |
| 24 hours | Copycat | 3126 | -33% | -69% | 12% |
| 24 hours | Not copycat | 5825 | +490% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3971 | -19% | -32% | +406% | -66% | -45% | -83% |
| skip: only … top traders still holding | 3209 | -42% | -65% | -53% | -80% | -54% | -87% |
| skip: top traders already selling | 3040 | -16% | -39% | -36% | -68% | +1161% | -82% |
| skip: coin is … min old | 1856 | -4% | -9% | -17% | -26% | -27% | -52% |
| skip: market cap $… outside range | 1051 | -5% | -2% | -9% | -6% | -10% | -16% |
| skip: liquidity only $… | 555 | -34% | -100% | -53% | -100% | -52% | -100% |
| skip: no DEX Screener price yet | 477 | - | - | - | - | - | - |
| skip: top traders only bought $… | 366 | -22% | -6% | -24% | -11% | -31% | -33% |
| skip: already holding it | 79 | +10% | -25% | -44% | -67% | -15% | -89% |
| skip: already up …% since the alert | 22 | -11% | -37% | -73% | -79% | -88% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -72% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | - | - |

## Coinbase trend rules

- Not started yet.
