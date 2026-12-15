# Paper-trading scoreboard

Updated 2026-12-15 21:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $50.19 (-49.8%) = cash $41.05 + open coins $9.14 (started $100.00)
- Closed trades: 199 | wins 57 | open 3
- Profit: -$49.73 | average win +$4.20 | average loss -$2.04
- Profit without the single best trade: -$62.37
- How trades ended: stop loss 141, take profit 56, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +24% |
| JokeBear | 12-15 21:00 | $3.02 | -14% |
| ODALL | 12-15 21:10 | $3.02 | -13% |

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

**Alert scorecard** (10424 FOMO alerts logged, 202 bought; 3839 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9306 | -21% | -29% | 26% | +18% | -22% |
| 6 hours | 9080 | -37% | -56% | 19% | -33% | -37% |
| 24 hours | 8731 | +316% | -74% | 14% | -29% | +324% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3645 | -11% | -18% | 29% |
| 1 hour | Not trending | 5652 | -28% | -41% | 23% |
| 1 hour | Graduated | 7152 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2150 | -59% | -100% | 10% |
| 6 hours | Trending | 3559 | -31% | -44% | 20% |
| 6 hours | Not trending | 5512 | -41% | -65% | 18% |
| 6 hours | Graduated | 6975 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2101 | -66% | -100% | 7% |
| 24 hours | Trending | 3418 | -36% | -66% | 15% |
| 24 hours | Not trending | 5304 | +544% | -79% | 13% |
| 24 hours | Graduated | 6702 | -32% | -62% | 16% |
| 24 hours | Still bonding | 2025 | +1470% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3245 | -6% | -16% | 31% |
| 1 hour | Not copycat | 6061 | -29% | -39% | 23% |
| 6 hours | Copycat | 3158 | -28% | -42% | 22% |
| 6 hours | Not copycat | 5922 | -42% | -65% | 17% |
| 24 hours | Copycat | 3067 | -33% | -69% | 12% |
| 24 hours | Not copycat | 5664 | +505% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3839 | -19% | -32% | +422% | -66% | -44% | -83% |
| skip: only … top traders still holding | 3099 | -43% | -66% | -52% | -80% | -53% | -87% |
| skip: top traders already selling | 2898 | -18% | -40% | -43% | -69% | +1199% | -82% |
| skip: coin is … min old | 1764 | -4% | -9% | -16% | -26% | -27% | -53% |
| skip: market cap $… outside range | 962 | -4% | -2% | -10% | -6% | -9% | -16% |
| skip: liquidity only $… | 544 | -33% | -100% | -54% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 462 | - | - | - | - | - | - |
| skip: top traders only bought $… | 361 | -22% | -6% | -23% | -11% | -31% | -34% |
| skip: already holding it | 78 | +11% | -27% | -48% | -72% | -13% | -88% |
| skip: bought it recently | 22 | -21% | -42% | -57% | -68% | -73% | -84% |
| skip: already up …% since the alert | 21 | -10% | -37% | -74% | -80% | -89% | -94% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -72% | -72% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
