# Paper-trading scoreboard

Updated 2026-12-08 16:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $59.31 (-40.7%) = cash $49.10 + open coins $10.21 (started $100.00)
- Closed trades: 92 | wins 24 | open 3
- Profit: -$40.27 | average win +$6.03 | average loss -$2.72
- Profit without the single best trade: -$52.91
- How trades ended: stop loss 68, take profit 24

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -22% |
| URANUS | 12-08 11:00 | $3.58 | +42% |
| ICG | 12-08 16:15 | $3.58 | -31% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 20:50 | 52iPuUUE | -$3.25 | stop loss (-85%) |
| 12-07 23:25 | SATS | -$1.57 | stop loss (-42%) |
| 12-07 21:45 | PUPPE | -$1.93 | stop loss (-52%) |
| 12-07 22:15 | AXOLOTL | +$5.17 | take profit (+152%) |
| 12-07 23:00 | PERIJOVE | -$1.85 | stop loss (-47%) |
| 12-08 02:30 | XStrategy | +$3.64 | take profit (+105%) |
| 12-08 01:50 | ballhog | +$3.89 | take profit (+112%) |
| 12-08 02:00 | CALLHOUSE | -$2.55 | stop loss (-65%) |
| 12-08 04:45 | T37 | -$1.80 | stop loss (-45%) |
| 12-08 08:25 | USFF | -$3.79 | stop loss (-99%) |

**Alert scorecard** (4389 FOMO alerts logged, 95 bought; 1517 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4038 | -19% | -31% | 25% | +33% | -20% |
| 6 hours | 3984 | -37% | -56% | 19% | -35% | -37% |
| 24 hours | 3418 | -38% | -74% | 13% | -2% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1593 | -14% | -21% | 27% |
| 1 hour | Not trending | 2445 | -23% | -42% | 24% |
| 1 hour | Graduated | 3147 | -10% | -18% | 29% |
| 1 hour | Still bonding | 891 | -51% | -100% | 10% |
| 6 hours | Trending | 1577 | -31% | -45% | 20% |
| 6 hours | Not trending | 2407 | -41% | -65% | 19% |
| 6 hours | Graduated | 3120 | -29% | -41% | 23% |
| 6 hours | Still bonding | 864 | -66% | -100% | 6% |
| 24 hours | Trending | 1347 | -30% | -67% | 15% |
| 24 hours | Not trending | 2071 | -44% | -79% | 12% |
| 24 hours | Graduated | 2688 | -32% | -62% | 15% |
| 24 hours | Still bonding | 730 | -61% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1577 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2461 | -26% | -45% | 21% |
| 6 hours | Copycat | 1569 | -27% | -38% | 25% |
| 6 hours | Not copycat | 2415 | -44% | -69% | 15% |
| 24 hours | Copycat | 1347 | -29% | -66% | 13% |
| 24 hours | Not copycat | 2071 | -45% | -80% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1517 | -20% | -36% | +1140% | -69% | -60% | -87% |
| skip: only … top traders still holding | 1410 | -40% | -68% | -55% | -81% | -48% | -88% |
| skip: top traders already selling | 1163 | -24% | -43% | -42% | -70% | -52% | -82% |
| skip: coin is … min old | 793 | -5% | -9% | -17% | -25% | -25% | -53% |
| skip: market cap $… outside range | 396 | -3% | -2% | -5% | -3% | -14% | -13% |
| skip: liquidity only $… | 214 | +13% | -100% | -47% | -100% | -35% | -100% |
| skip: top traders only bought $… | 147 | -18% | -4% | -19% | -9% | -23% | -27% |
| skip: no DEX Screener price yet | 107 | - | - | - | - | - | - |
| skip: already holding it | 37 | +45% | -23% | -44% | -76% | -2% | -92% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -77% | -87% |
| skip: already up …% since the alert | 8 | +10% | -58% | -83% | -89% | -91% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
