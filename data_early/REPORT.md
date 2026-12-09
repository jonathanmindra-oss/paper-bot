# Paper-trading scoreboard

Updated 2026-12-09 05:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $50.35 (-49.7%) = cash $41.46 + open coins $8.89 (started $100.00)
- Closed trades: 99 | wins 25 | open 3
- Profit: -$48.39 | average win +$5.90 | average loss -$2.65
- Profit without the single best trade: -$61.03
- How trades ended: stop loss 74, take profit 25

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -4% |
| URANUS | 12-08 11:00 | $3.58 | -0% |
| cpRAGK3Y | 12-09 05:30 | $3.10 | -34% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-08 02:00 | CALLHOUSE | -$2.55 | stop loss (-65%) |
| 12-08 04:45 | T37 | -$1.80 | stop loss (-45%) |
| 12-08 08:25 | USFF | -$3.79 | stop loss (-99%) |
| 12-08 16:30 | ICG | -$2.13 | stop loss (-59%) |
| 12-08 17:20 | SHIPORDIE | -$2.06 | stop loss (-59%) |
| 12-08 17:35 | 401k | -$2.08 | stop loss (-62%) |
| 12-08 18:50 | ECCHI | -$1.33 | stop loss (-40%) |
| 12-08 19:35 | seih88Pk | -$1.99 | stop loss (-63%) |
| 12-08 20:25 | INU | +$2.90 | take profit (+100%) |
| 12-09 03:20 | GIRO | -$1.43 | stop loss (-44%) |

**Alert scorecard** (4849 FOMO alerts logged, 102 bought; 1728 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4453 | -20% | -32% | 25% | +30% | -21% |
| 6 hours | 4294 | -37% | -56% | 19% | -36% | -37% |
| 24 hours | 3914 | -38% | -75% | 14% | -5% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1767 | -14% | -22% | 27% |
| 1 hour | Not trending | 2686 | -24% | -42% | 24% |
| 1 hour | Graduated | 3487 | -11% | -20% | 29% |
| 1 hour | Still bonding | 966 | -53% | -100% | 10% |
| 6 hours | Trending | 1701 | -31% | -45% | 20% |
| 6 hours | Not trending | 2593 | -40% | -65% | 19% |
| 6 hours | Graduated | 3352 | -28% | -41% | 23% |
| 6 hours | Still bonding | 942 | -66% | -100% | 6% |
| 24 hours | Trending | 1551 | -30% | -67% | 16% |
| 24 hours | Not trending | 2363 | -43% | -79% | 13% |
| 24 hours | Graduated | 3077 | -32% | -63% | 16% |
| 24 hours | Still bonding | 837 | -62% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1697 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2756 | -27% | -44% | 21% |
| 6 hours | Copycat | 1648 | -26% | -39% | 24% |
| 6 hours | Not copycat | 2646 | -43% | -67% | 16% |
| 24 hours | Copycat | 1547 | -28% | -67% | 14% |
| 24 hours | Not copycat | 2367 | -45% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1728 | -20% | -33% | +1015% | -69% | -59% | -87% |
| skip: only … top traders still holding | 1524 | -40% | -67% | -55% | -81% | -50% | -88% |
| skip: top traders already selling | 1318 | -24% | -42% | -40% | -69% | -49% | -83% |
| skip: coin is … min old | 880 | -6% | -10% | -17% | -26% | -25% | -53% |
| skip: market cap $… outside range | 422 | -4% | -2% | -5% | -3% | -14% | -12% |
| skip: liquidity only $… | 244 | +3% | -100% | -51% | -100% | -38% | -100% |
| skip: top traders only bought $… | 158 | -19% | -5% | -19% | -9% | -25% | -28% |
| skip: no DEX Screener price yet | 133 | - | - | - | - | - | - |
| skip: already holding it | 38 | +42% | -30% | -45% | -76% | +16% | -89% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -87% | -92% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
