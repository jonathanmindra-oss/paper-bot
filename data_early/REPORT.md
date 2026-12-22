# Paper-trading scoreboard

Updated 2026-12-22 02:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $14.14 (-85.9%) = cash $10.54 + open coins $3.60 (started $100.00)
- Closed trades: 303 | wins 78 | open 2
- Profit: -$85.46 | average win +$3.93 | average loss -$1.74
- Profit without the single best trade: -$98.10
- How trades ended: stop loss 223, take profit 76, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| fun | 12-22 01:50 | $2.00 | -18% |
| BITCOIN | 12-22 02:00 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-21 20:40 | perc | +$2.98 | take profit (+154%) |
| 12-21 18:45 | Inked | -$1.03 | stop loss (-50%) |
| 12-21 18:40 | GRAB | -$1.32 | stop loss (-66%) |
| 12-21 21:10 | Vodka | +$2.05 | take profit (+107%) |
| 12-21 20:50 | LOOM | -$1.12 | stop loss (-55%) |
| 12-21 22:45 | Petryk | -$1.03 | stop loss (-51%) |
| 12-21 23:50 | GLAB | -$1.12 | stop loss (-55%) |
| 12-22 00:15 | LANA | -$1.28 | stop loss (-63%) |
| 12-22 00:20 | Pilly | +$8.10 | take profit (+415%) |
| 12-22 01:05 | after | -$0.96 | stop loss (-47%) |

**Alert scorecard** (15696 FOMO alerts logged, 305 bought; 6154 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 14154 | -21% | -28% | 26% | +6% | -22% |
| 6 hours | 13876 | +1% | -53% | 19% | -22% | +1% |
| 24 hours | 13306 | +198% | -72% | 15% | -14% | +203% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5483 | -11% | -18% | 29% |
| 1 hour | Not trending | 8656 | -28% | -39% | 23% |
| 1 hour | Graduated | 11017 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3133 | -61% | -100% | 10% |
| 6 hours | Trending | 5374 | -26% | -41% | 21% |
| 6 hours | Not trending | 8487 | +18% | -63% | 18% |
| 6 hours | Graduated | 10764 | +20% | -38% | 22% |
| 6 hours | Still bonding | 3108 | -67% | -100% | 7% |
| 24 hours | Trending | 5162 | -26% | -64% | 17% |
| 24 hours | Not trending | 8129 | +341% | -78% | 13% |
| 24 hours | Graduated | 10349 | -27% | -61% | 17% |
| 24 hours | Still bonding | 2953 | +989% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4615 | -10% | -17% | 30% |
| 1 hour | Not copycat | 9539 | -26% | -35% | 24% |
| 6 hours | Copycat | 4552 | -25% | -41% | 22% |
| 6 hours | Not copycat | 9324 | +13% | -61% | 18% |
| 24 hours | Copycat | 4435 | -33% | -67% | 12% |
| 24 hours | Not copycat | 8871 | +313% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6154 | -17% | -28% | +260% | -58% | -38% | -77% |
| skip: only … top traders still holding | 4642 | -41% | -61% | -52% | -78% | -53% | -86% |
| skip: top traders already selling | 4356 | -18% | -39% | -36% | -67% | +791% | -81% |
| skip: coin is … min old | 2870 | -4% | -8% | -13% | -23% | -23% | -49% |
| skip: market cap $… outside range | 1357 | -6% | -2% | +357% | -8% | -16% | -24% |
| skip: liquidity only $… | 852 | -41% | -100% | -56% | -100% | -26% | -100% |
| skip: no DEX Screener price yet | 604 | - | - | - | - | - | - |
| skip: top traders only bought $… | 519 | -19% | -6% | -23% | -13% | -30% | -37% |
| skip: already holding it | 117 | +5% | -28% | -21% | -58% | +5% | -84% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
