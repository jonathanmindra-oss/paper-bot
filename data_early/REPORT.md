# Paper-trading scoreboard

Updated 2026-12-16 03:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $43.60 (-56.4%) = cash $35.81 + open coins $7.79 (started $100.00)
- Closed trades: 204 | wins 57 | open 2
- Profit: -$57.99 | average win +$4.20 | average loss -$2.02
- Profit without the single best trade: -$70.63
- How trades ended: stop loss 146, take profit 56, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +44% |
| ODALL | 12-15 21:10 | $3.02 | +8% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-15 10:20 | edgekit | -$1.52 | stop loss (-54%) |
| 12-15 13:30 | KESTREL | +$3.85 | take profit (+148%) |
| 12-15 17:30 | SMALLFRY | +$4.39 | take profit (+156%) |
| 12-15 18:10 | BROK | -$1.42 | stop loss (-44%) |
| 12-15 19:15 | DMR | -$1.29 | stop loss (-41%) |
| 12-15 21:55 | JokeBear | -$1.31 | stop loss (-42%) |
| 12-15 23:05 | Pigger | -$1.42 | stop loss (-47%) |
| 12-16 01:10 | OMNI | -$1.50 | stop loss (-52%) |
| 12-16 01:15 | ANIMAKER | -$1.58 | stop loss (-55%) |
| 12-16 02:25 | MIMI | -$2.45 | stop loss (-92%) |

**Alert scorecard** (10718 FOMO alerts logged, 206 bought; 3939 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9586 | -21% | -29% | 26% | +16% | -22% |
| 6 hours | 9355 | -35% | -56% | 19% | -23% | -36% |
| 24 hours | 8906 | +309% | -74% | 14% | -30% | +316% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3785 | -12% | -18% | 29% |
| 1 hour | Not trending | 5792 | -28% | -41% | 23% |
| 1 hour | Graduated | 7404 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2178 | -60% | -100% | 10% |
| 6 hours | Trending | 3671 | -28% | -44% | 20% |
| 6 hours | Not trending | 5675 | -40% | -65% | 18% |
| 6 hours | Graduated | 7195 | -26% | -41% | 22% |
| 6 hours | Still bonding | 2156 | -66% | -100% | 8% |
| 24 hours | Trending | 3487 | -36% | -66% | 15% |
| 24 hours | Not trending | 5410 | +532% | -79% | 13% |
| 24 hours | Graduated | 6841 | -33% | -62% | 16% |
| 24 hours | Still bonding | 2061 | +1443% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3402 | -7% | -15% | 31% |
| 1 hour | Not copycat | 6184 | -30% | -40% | 22% |
| 6 hours | Copycat | 3269 | -22% | -41% | 23% |
| 6 hours | Not copycat | 6086 | -43% | -65% | 17% |
| 24 hours | Copycat | 3116 | -33% | -69% | 12% |
| 24 hours | Not copycat | 5790 | +493% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3939 | -19% | -32% | +415% | -67% | -45% | -83% |
| skip: only … top traders still holding | 3174 | -42% | -65% | -53% | -80% | -53% | -87% |
| skip: top traders already selling | 2974 | -19% | -40% | -36% | -68% | +1169% | -82% |
| skip: coin is … min old | 1820 | -4% | -9% | -16% | -26% | -27% | -52% |
| skip: market cap $… outside range | 1020 | -5% | -2% | -10% | -6% | -10% | -16% |
| skip: liquidity only $… | 552 | -34% | -100% | -54% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 473 | - | - | - | - | - | - |
| skip: top traders only bought $… | 365 | -22% | -6% | -24% | -11% | -31% | -32% |
| skip: already holding it | 79 | +10% | -25% | -43% | -67% | -15% | -89% |
| skip: already up …% since the alert | 22 | -11% | -37% | -74% | -80% | -88% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -72% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | - | - |

## Coinbase trend rules

- Not started yet.
