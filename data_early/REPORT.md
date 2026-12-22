# Paper-trading scoreboard

Updated 2026-12-22 12:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $14.15 (-85.8%) = cash $10.50 + open coins $3.65 (started $100.00)
- Closed trades: 312 | wins 81 | open 2
- Profit: -$85.50 | average win +$3.87 | average loss -$1.73
- Profit without the single best trade: -$98.14
- How trades ended: stop loss 229, take profit 79, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| oli | 12-22 06:45 | $2.00 | -30% |
| ROOT | 12-22 12:00 | $2.00 | +13% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 01:05 | after | -$0.96 | stop loss (-47%) |
| 12-22 02:10 | fun | -$0.92 | stop loss (-45%) |
| 12-22 02:05 | BITCOIN | -$1.50 | stop loss (-74%) |
| 12-22 03:25 | PERC | -$1.50 | stop loss (-75%) |
| 12-22 05:35 | jesus | -$0.84 | stop loss (-41%) |
| 12-22 05:10 | Light | -$0.96 | stop loss (-47%) |
| 12-22 05:45 | SOLT | +$2.17 | take profit (+113%) |
| 12-22 06:15 | RYOSHI | +$2.34 | take profit (+121%) |
| 12-22 07:50 | auracat | +$2.05 | take profit (+106%) |
| 12-22 09:10 | うみ | -$0.88 | stop loss (-43%) |

**Alert scorecard** (16093 FOMO alerts logged, 314 bought; 6382 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 14561 | -20% | -28% | 26% | +5% | -21% |
| 6 hours | 14420 | +0% | -53% | 19% | -14% | +1% |
| 24 hours | 13647 | +192% | -73% | 14% | -16% | +196% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5649 | -10% | -18% | 29% |
| 1 hour | Not trending | 8889 | -27% | -39% | 24% |
| 1 hour | Graduated | 11326 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3231 | -57% | -100% | 10% |
| 6 hours | Trending | 5585 | -26% | -40% | 21% |
| 6 hours | Not trending | 8812 | +17% | -62% | 18% |
| 6 hours | Graduated | 11225 | +19% | -37% | 23% |
| 6 hours | Still bonding | 3191 | -66% | -100% | 8% |
| 24 hours | Trending | 5284 | -27% | -65% | 17% |
| 24 hours | Not trending | 8348 | +330% | -78% | 13% |
| 24 hours | Graduated | 10586 | -28% | -61% | 17% |
| 24 hours | Still bonding | 3057 | +952% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4689 | -11% | -17% | 30% |
| 1 hour | Not copycat | 9872 | -25% | -34% | 24% |
| 6 hours | Copycat | 4667 | -24% | -41% | 22% |
| 6 hours | Not copycat | 9753 | +12% | -60% | 18% |
| 24 hours | Copycat | 4521 | -34% | -68% | 12% |
| 24 hours | Not copycat | 9126 | +303% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6382 | -17% | -28% | +248% | -58% | -37% | -76% |
| skip: only … top traders still holding | 4746 | -40% | -62% | -51% | -78% | -54% | -86% |
| skip: top traders already selling | 4471 | -16% | -39% | -35% | -67% | +767% | -82% |
| skip: coin is … min old | 2970 | -3% | -8% | -13% | -22% | -24% | -49% |
| skip: market cap $… outside range | 1381 | -5% | -2% | +343% | -8% | -16% | -24% |
| skip: liquidity only $… | 870 | -41% | -100% | -56% | -100% | -28% | -100% |
| skip: no DEX Screener price yet | 607 | - | - | - | - | - | - |
| skip: top traders only bought $… | 536 | -19% | -6% | -22% | -13% | -31% | -40% |
| skip: already holding it | 124 | +2% | -32% | -21% | -56% | +4% | -84% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
