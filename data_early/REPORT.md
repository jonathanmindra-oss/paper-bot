# Paper-trading scoreboard

Updated 2026-12-20 02:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $2.60 (-97.4%) = cash $1.22 + open coins $1.38 (started $100.00)
- Closed trades: 267 | wins 67 | open 1
- Profit: -$96.78 | average win +$3.95 | average loss -$1.81
- Profit without the single best trade: -$109.42
- How trades ended: stop loss 198, take profit 65, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| DECLAUDE | 12-20 02:10 | $2.00 | -31% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-19 19:25 | INSTAR | +$2.98 | take profit (+154%) |
| 12-19 19:05 | WEWO | -$0.85 | stop loss (-41%) |
| 12-19 20:20 | Quinn | -$1.09 | stop loss (-54%) |
| 12-19 22:10 | Hammy | -$0.93 | stop loss (-45%) |
| 12-19 22:20 | GROOM | -$0.97 | stop loss (-48%) |
| 12-19 22:35 | COAL | -$1.12 | stop loss (-55%) |
| 12-20 00:50 | ataky | -$1.56 | stop loss (-78%) |
| 12-20 01:05 | Jade | -$1.33 | stop loss (-66%) |
| 12-20 01:10 | clavcoin | -$1.94 | stop loss (-97%) |
| 12-20 01:55 | Imagine | -$1.23 | stop loss (-61%) |

**Alert scorecard** (13895 FOMO alerts logged, 268 bought; 5426 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12539 | -21% | -28% | 25% | +7% | -22% |
| 6 hours | 12374 | -34% | -54% | 19% | -21% | -34% |
| 24 hours | 11949 | +223% | -72% | 14% | -17% | +228% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4853 | -11% | -18% | 29% |
| 1 hour | Not trending | 7677 | -27% | -39% | 23% |
| 1 hour | Graduated | 9738 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2797 | -60% | -100% | 10% |
| 6 hours | Trending | 4793 | -26% | -42% | 21% |
| 6 hours | Not trending | 7572 | -39% | -63% | 18% |
| 6 hours | Graduated | 9608 | -25% | -39% | 22% |
| 6 hours | Still bonding | 2762 | -66% | -100% | 7% |
| 24 hours | Trending | 4618 | -31% | -65% | 16% |
| 24 hours | Not trending | 7322 | +384% | -78% | 13% |
| 24 hours | Graduated | 9282 | -29% | -61% | 16% |
| 24 hours | Still bonding | 2663 | +1104% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4297 | -10% | -17% | 30% |
| 1 hour | Not copycat | 8242 | -27% | -37% | 23% |
| 6 hours | Copycat | 4257 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8117 | -40% | -63% | 18% |
| 24 hours | Copycat | 4127 | -33% | -67% | 12% |
| 24 hours | Not copycat | 7822 | +358% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5426 | -18% | -28% | +296% | -60% | -44% | -79% |
| skip: only … top traders still holding | 4122 | -41% | -63% | -52% | -79% | -53% | -87% |
| skip: top traders already selling | 3863 | -17% | -39% | -35% | -67% | +866% | -82% |
| skip: coin is … min old | 2465 | -4% | -9% | -15% | -24% | -26% | -48% |
| skip: market cap $… outside range | 1248 | -5% | -2% | -11% | -8% | -15% | -22% |
| skip: liquidity only $… | 754 | -39% | -100% | -55% | -100% | -22% | -100% |
| skip: no DEX Screener price yet | 552 | - | - | - | - | - | - |
| skip: top traders only bought $… | 455 | -17% | -6% | -21% | -12% | -28% | -37% |
| skip: already holding it | 105 | +4% | -32% | -20% | -62% | -20% | -87% |
| skip: already up …% since the alert | 27 | -18% | -38% | -69% | -76% | -84% | -92% |
| skip: bought it recently | 25 | -1% | -34% | -45% | -63% | -44% | -82% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
