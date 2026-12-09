# Paper-trading scoreboard

Updated 2026-12-09 00:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $51.92 (-48.1%) = cash $45.99 + open coins $5.93 (started $100.00)
- Closed trades: 98 | wins 25 | open 2
- Profit: -$46.96 | average win +$5.90 | average loss -$2.67
- Profit without the single best trade: -$59.60
- How trades ended: stop loss 73, take profit 25

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -19% |
| URANUS | 12-08 11:00 | $3.58 | -12% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-08 01:50 | ballhog | +$3.89 | take profit (+112%) |
| 12-08 02:00 | CALLHOUSE | -$2.55 | stop loss (-65%) |
| 12-08 04:45 | T37 | -$1.80 | stop loss (-45%) |
| 12-08 08:25 | USFF | -$3.79 | stop loss (-99%) |
| 12-08 16:30 | ICG | -$2.13 | stop loss (-59%) |
| 12-08 17:20 | SHIPORDIE | -$2.06 | stop loss (-59%) |
| 12-08 17:35 | 401k | -$2.08 | stop loss (-62%) |
| 12-08 18:50 | ECCHI | -$1.33 | stop loss (-40%) |
| 12-08 19:35 | seih88Pk | -$1.99 | stop loss (-63%) |
| 12-08 20:25 | INU | +$2.90 | take profit (+100%) |

**Alert scorecard** (4699 FOMO alerts logged, 100 bought; 1661 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4287 | -19% | -31% | 25% | +30% | -21% |
| 6 hours | 4133 | -37% | -56% | 19% | -36% | -37% |
| 24 hours | 3798 | -37% | -74% | 14% | -3% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1697 | -13% | -22% | 28% |
| 1 hour | Not trending | 2590 | -23% | -41% | 24% |
| 1 hour | Graduated | 3346 | -10% | -19% | 30% |
| 1 hour | Still bonding | 941 | -52% | -100% | 10% |
| 6 hours | Trending | 1622 | -31% | -45% | 20% |
| 6 hours | Not trending | 2511 | -40% | -65% | 19% |
| 6 hours | Graduated | 3211 | -28% | -40% | 23% |
| 6 hours | Still bonding | 922 | -67% | -100% | 6% |
| 24 hours | Trending | 1504 | -30% | -67% | 16% |
| 24 hours | Not trending | 2294 | -42% | -79% | 13% |
| 24 hours | Graduated | 2982 | -31% | -62% | 16% |
| 24 hours | Still bonding | 816 | -61% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1647 | -9% | -16% | 32% |
| 1 hour | Not copycat | 2640 | -26% | -44% | 21% |
| 6 hours | Copycat | 1602 | -25% | -38% | 25% |
| 6 hours | Not copycat | 2531 | -44% | -69% | 16% |
| 24 hours | Copycat | 1526 | -27% | -66% | 14% |
| 24 hours | Not copycat | 2272 | -44% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1661 | -20% | -35% | +1076% | -69% | -58% | -86% |
| skip: only … top traders still holding | 1482 | -40% | -68% | -55% | -81% | -48% | -87% |
| skip: top traders already selling | 1250 | -23% | -42% | -41% | -70% | -48% | -83% |
| skip: coin is … min old | 863 | -6% | -10% | -16% | -26% | -24% | -53% |
| skip: market cap $… outside range | 418 | -4% | -2% | -4% | -3% | -14% | -13% |
| skip: liquidity only $… | 233 | +5% | -100% | -49% | -100% | -37% | -100% |
| skip: top traders only bought $… | 157 | -19% | -5% | -19% | -9% | -24% | -27% |
| skip: no DEX Screener price yet | 130 | - | - | - | - | - | - |
| skip: already holding it | 38 | +42% | -30% | -44% | -76% | +18% | -92% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -77% | -87% |
| skip: already up …% since the alert | 9 | +6% | -51% | -83% | -89% | -92% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
