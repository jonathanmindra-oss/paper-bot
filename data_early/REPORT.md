# Paper-trading scoreboard

Updated 2026-12-15 21:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $51.66 (-48.3%) = cash $44.07 + open coins $7.59 (started $100.00)
- Closed trades: 199 | wins 57 | open 2
- Profit: -$49.73 | average win +$4.20 | average loss -$2.04
- Profit without the single best trade: -$62.37
- How trades ended: stop loss 141, take profit 56, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +46% |
| JokeBear | 12-15 21:00 | $3.02 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-15 02:10 | rayray | -$1.95 | stop loss (-81%) |
| 12-15 01:05 | BERD | +$3.94 | take profit (+170%) |
| 12-15 02:40 | LUCI | -$1.06 | stop loss (-41%) |
| 12-15 02:40 | CSC | +$2.52 | take profit (+105%) |
| 12-15 02:55 | meehm | +$3.02 | take profit (+120%) |
| 12-15 10:20 | edgekit | -$1.52 | stop loss (-54%) |
| 12-15 13:30 | KESTREL | +$3.85 | take profit (+148%) |
| 12-15 17:30 | SMALLFRY | +$4.39 | take profit (+156%) |
| 12-15 18:10 | BROK | -$1.42 | stop loss (-44%) |
| 12-15 19:15 | DMR | -$1.29 | stop loss (-41%) |

**Alert scorecard** (10387 FOMO alerts logged, 201 bought; 3835 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9254 | -21% | -29% | 26% | +18% | -22% |
| 6 hours | 9057 | -37% | -56% | 19% | -33% | -37% |
| 24 hours | 8706 | +317% | -74% | 14% | -29% | +325% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3622 | -11% | -18% | 29% |
| 1 hour | Not trending | 5623 | -28% | -41% | 23% |
| 1 hour | Graduated | 7115 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2135 | -60% | -100% | 10% |
| 6 hours | Trending | 3551 | -31% | -44% | 20% |
| 6 hours | Not trending | 5497 | -42% | -66% | 18% |
| 6 hours | Graduated | 6956 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2097 | -66% | -100% | 7% |
| 24 hours | Trending | 3404 | -36% | -67% | 15% |
| 24 hours | Not trending | 5293 | +545% | -79% | 13% |
| 24 hours | Graduated | 6679 | -32% | -63% | 16% |
| 24 hours | Still bonding | 2023 | +1472% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3225 | -7% | -16% | 31% |
| 1 hour | Not copycat | 6029 | -29% | -39% | 23% |
| 6 hours | Copycat | 3147 | -28% | -42% | 22% |
| 6 hours | Not copycat | 5910 | -42% | -65% | 17% |
| 24 hours | Copycat | 3052 | -33% | -69% | 12% |
| 24 hours | Not copycat | 5654 | +506% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3835 | -19% | -32% | +424% | -66% | -44% | -83% |
| skip: only … top traders still holding | 3089 | -43% | -66% | -52% | -80% | -53% | -87% |
| skip: top traders already selling | 2889 | -19% | -40% | -43% | -69% | +1201% | -82% |
| skip: coin is … min old | 1762 | -4% | -9% | -16% | -26% | -27% | -53% |
| skip: market cap $… outside range | 956 | -4% | -2% | -10% | -6% | -9% | -15% |
| skip: liquidity only $… | 544 | -33% | -100% | -55% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 458 | - | - | - | - | - | - |
| skip: top traders only bought $… | 361 | -22% | -6% | -23% | -10% | -31% | -32% |
| skip: already holding it | 74 | +11% | -27% | -48% | -72% | -13% | -88% |
| skip: bought it recently | 22 | -21% | -42% | -57% | -68% | -73% | -84% |
| skip: already up …% since the alert | 21 | -10% | -37% | -74% | -80% | -89% | -94% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 2 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
