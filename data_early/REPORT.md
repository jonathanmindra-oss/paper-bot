# Paper-trading scoreboard

Updated 2026-12-15 23:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $48.06 (-51.9%) = cash $41.34 + open coins $6.72 (started $100.00)
- Closed trades: 201 | wins 57 | open 2
- Profit: -$52.46 | average win +$4.20 | average loss -$2.03
- Profit without the single best trade: -$65.10
- How trades ended: stop loss 143, take profit 56, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +7% |
| ODALL | 12-15 21:10 | $3.02 | +11% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-15 02:40 | LUCI | -$1.06 | stop loss (-41%) |
| 12-15 02:40 | CSC | +$2.52 | take profit (+105%) |
| 12-15 02:55 | meehm | +$3.02 | take profit (+120%) |
| 12-15 10:20 | edgekit | -$1.52 | stop loss (-54%) |
| 12-15 13:30 | KESTREL | +$3.85 | take profit (+148%) |
| 12-15 17:30 | SMALLFRY | +$4.39 | take profit (+156%) |
| 12-15 18:10 | BROK | -$1.42 | stop loss (-44%) |
| 12-15 19:15 | DMR | -$1.29 | stop loss (-41%) |
| 12-15 21:55 | JokeBear | -$1.31 | stop loss (-42%) |
| 12-15 23:05 | Pigger | -$1.42 | stop loss (-47%) |

**Alert scorecard** (10546 FOMO alerts logged, 203 bought; 3903 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9424 | -21% | -29% | 26% | +17% | -22% |
| 6 hours | 9148 | -37% | -56% | 19% | -33% | -38% |
| 24 hours | 8797 | +313% | -74% | 14% | -29% | +321% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3712 | -11% | -18% | 29% |
| 1 hour | Not trending | 5703 | -28% | -41% | 23% |
| 1 hour | Graduated | 7260 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2160 | -59% | -100% | 10% |
| 6 hours | Trending | 3588 | -31% | -44% | 20% |
| 6 hours | Not trending | 5551 | -41% | -65% | 18% |
| 6 hours | Graduated | 7030 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2114 | -66% | -100% | 7% |
| 24 hours | Trending | 3443 | -36% | -66% | 15% |
| 24 hours | Not trending | 5345 | +539% | -79% | 13% |
| 24 hours | Graduated | 6753 | -32% | -62% | 16% |
| 24 hours | Still bonding | 2040 | +1459% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3314 | -6% | -16% | 31% |
| 1 hour | Not copycat | 6110 | -30% | -40% | 23% |
| 6 hours | Copycat | 3187 | -28% | -42% | 22% |
| 6 hours | Not copycat | 5961 | -42% | -65% | 17% |
| 24 hours | Copycat | 3092 | -33% | -69% | 12% |
| 24 hours | Not copycat | 5705 | +501% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3903 | -19% | -32% | +420% | -67% | -45% | -83% |
| skip: only … top traders still holding | 3118 | -42% | -65% | -53% | -80% | -53% | -87% |
| skip: top traders already selling | 2925 | -19% | -40% | -43% | -69% | +1189% | -82% |
| skip: coin is … min old | 1803 | -4% | -9% | -16% | -26% | -27% | -52% |
| skip: market cap $… outside range | 985 | -5% | -2% | -10% | -6% | -10% | -16% |
| skip: liquidity only $… | 547 | -33% | -100% | -54% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 469 | - | - | - | - | - | - |
| skip: top traders only bought $… | 362 | -22% | -6% | -24% | -11% | -31% | -33% |
| skip: already holding it | 79 | +10% | -25% | -47% | -71% | -13% | -88% |
| skip: already up …% since the alert | 22 | -10% | -37% | -74% | -80% | -89% | -94% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
