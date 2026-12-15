# Paper-trading scoreboard

Updated 2026-12-15 19:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $51.03 (-49.0%) = cash $45.29 + open coins $5.74 (started $100.00)
- Closed trades: 198 | wins 57 | open 2
- Profit: -$48.44 | average win +$4.20 | average loss -$2.04
- Profit without the single best trade: -$61.08
- How trades ended: stop loss 140, take profit 56, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | -15% |
| DMR | 12-15 19:10 | $3.09 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 21:55 | PQC | -$1.88 | stop loss (-75%) |
| 12-15 02:10 | rayray | -$1.95 | stop loss (-81%) |
| 12-15 01:05 | BERD | +$3.94 | take profit (+170%) |
| 12-15 02:40 | LUCI | -$1.06 | stop loss (-41%) |
| 12-15 02:40 | CSC | +$2.52 | take profit (+105%) |
| 12-15 02:55 | meehm | +$3.02 | take profit (+120%) |
| 12-15 10:20 | edgekit | -$1.52 | stop loss (-54%) |
| 12-15 13:30 | KESTREL | +$3.85 | take profit (+148%) |
| 12-15 17:30 | SMALLFRY | +$4.39 | take profit (+156%) |
| 12-15 18:10 | BROK | -$1.42 | stop loss (-44%) |

**Alert scorecard** (10259 FOMO alerts logged, 200 bought; 3822 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9170 | -23% | -29% | 26% | +12% | -24% |
| 6 hours | 9020 | -37% | -56% | 19% | -34% | -37% |
| 24 hours | 8629 | +319% | -74% | 14% | -29% | +327% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3595 | -14% | -18% | 29% |
| 1 hour | Not trending | 5566 | -29% | -41% | 23% |
| 1 hour | Graduated | 7047 | -12% | -16% | 30% |
| 1 hour | Still bonding | 2119 | -60% | -100% | 10% |
| 6 hours | Trending | 3525 | -31% | -44% | 20% |
| 6 hours | Not trending | 5486 | -41% | -65% | 18% |
| 6 hours | Graduated | 6923 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2093 | -66% | -100% | 7% |
| 24 hours | Trending | 3375 | -36% | -67% | 15% |
| 24 hours | Not trending | 5245 | +548% | -79% | 13% |
| 24 hours | Graduated | 6619 | -34% | -63% | 16% |
| 24 hours | Still bonding | 2006 | +1485% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3197 | -12% | -16% | 31% |
| 1 hour | Not copycat | 5973 | -29% | -39% | 23% |
| 6 hours | Copycat | 3138 | -28% | -43% | 22% |
| 6 hours | Not copycat | 5882 | -42% | -65% | 17% |
| 24 hours | Copycat | 3031 | -33% | -69% | 12% |
| 24 hours | Not copycat | 5598 | +510% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3822 | -19% | -32% | +425% | -66% | -44% | -84% |
| skip: only … top traders still holding | 3055 | -43% | -66% | -52% | -80% | -53% | -87% |
| skip: top traders already selling | 2844 | -25% | -41% | -43% | -69% | +1212% | -82% |
| skip: coin is … min old | 1744 | -4% | -9% | -16% | -26% | -27% | -53% |
| skip: market cap $… outside range | 948 | -4% | -2% | -10% | -6% | -10% | -16% |
| skip: liquidity only $… | 537 | -32% | -100% | -55% | -100% | -52% | -100% |
| skip: no DEX Screener price yet | 447 | - | - | - | - | - | - |
| skip: top traders only bought $… | 359 | -22% | -6% | -23% | -10% | -31% | -32% |
| skip: already holding it | 74 | +11% | -27% | -48% | -72% | -13% | -88% |
| skip: bought it recently | 22 | -21% | -42% | -57% | -68% | -73% | -84% |
| skip: already up …% since the alert | 21 | -10% | -37% | -74% | -80% | -89% | -94% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
