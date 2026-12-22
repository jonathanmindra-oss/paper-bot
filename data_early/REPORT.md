# Paper-trading scoreboard

Updated 2026-12-22 04:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $10.15 (-89.8%) = cash $6.62 + open coins $3.53 (started $100.00)
- Closed trades: 306 | wins 78 | open 2
- Profit: -$89.38 | average win +$3.93 | average loss -$1.74
- Profit without the single best trade: -$102.02
- How trades ended: stop loss 226, take profit 76, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| jesus | 12-22 04:35 | $2.00 | -19% |
| Light | 12-22 04:50 | $2.00 | -3% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-21 21:10 | Vodka | +$2.05 | take profit (+107%) |
| 12-21 20:50 | LOOM | -$1.12 | stop loss (-55%) |
| 12-21 22:45 | Petryk | -$1.03 | stop loss (-51%) |
| 12-21 23:50 | GLAB | -$1.12 | stop loss (-55%) |
| 12-22 00:15 | LANA | -$1.28 | stop loss (-63%) |
| 12-22 00:20 | Pilly | +$8.10 | take profit (+415%) |
| 12-22 01:05 | after | -$0.96 | stop loss (-47%) |
| 12-22 02:10 | fun | -$0.92 | stop loss (-45%) |
| 12-22 02:05 | BITCOIN | -$1.50 | stop loss (-74%) |
| 12-22 03:25 | PERC | -$1.50 | stop loss (-75%) |

**Alert scorecard** (15823 FOMO alerts logged, 308 bought; 6208 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 14294 | -21% | -28% | 26% | +5% | -21% |
| 6 hours | 14027 | +0% | -53% | 19% | -23% | +1% |
| 24 hours | 13399 | +196% | -72% | 15% | -15% | +201% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5537 | -10% | -18% | 29% |
| 1 hour | Not trending | 8734 | -27% | -39% | 23% |
| 1 hour | Graduated | 11130 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3160 | -59% | -100% | 10% |
| 6 hours | Trending | 5429 | -27% | -41% | 21% |
| 6 hours | Not trending | 8583 | +17% | -62% | 18% |
| 6 hours | Graduated | 10901 | +20% | -38% | 22% |
| 6 hours | Still bonding | 3122 | -67% | -100% | 7% |
| 24 hours | Trending | 5191 | -26% | -64% | 17% |
| 24 hours | Not trending | 8193 | +338% | -78% | 13% |
| 24 hours | Graduated | 10419 | -27% | -61% | 17% |
| 24 hours | Still bonding | 2976 | +980% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4645 | -10% | -17% | 30% |
| 1 hour | Not copycat | 9649 | -26% | -35% | 24% |
| 6 hours | Copycat | 4593 | -25% | -42% | 21% |
| 6 hours | Not copycat | 9434 | +13% | -61% | 18% |
| 24 hours | Copycat | 4438 | -33% | -67% | 12% |
| 24 hours | Not copycat | 8961 | +310% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6208 | -17% | -28% | +256% | -58% | -37% | -76% |
| skip: only … top traders still holding | 4677 | -41% | -61% | -52% | -78% | -53% | -86% |
| skip: top traders already selling | 4393 | -16% | -39% | -36% | -67% | +786% | -81% |
| skip: coin is … min old | 2905 | -4% | -8% | -13% | -23% | -23% | -48% |
| skip: market cap $… outside range | 1365 | -6% | -2% | +351% | -8% | -16% | -24% |
| skip: liquidity only $… | 856 | -40% | -100% | -56% | -100% | -27% | -100% |
| skip: no DEX Screener price yet | 604 | - | - | - | - | - | - |
| skip: top traders only bought $… | 522 | -19% | -6% | -23% | -13% | -30% | -39% |
| skip: already holding it | 119 | +5% | -28% | -21% | -58% | +4% | -85% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
