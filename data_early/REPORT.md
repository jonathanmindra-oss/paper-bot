# Paper-trading scoreboard

Updated 2026-12-08 23:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $51.50 (-48.5%) = cash $45.99 + open coins $5.51 (started $100.00)
- Closed trades: 98 | wins 25 | open 2
- Profit: -$46.96 | average win +$5.90 | average loss -$2.67
- Profit without the single best trade: -$59.60
- How trades ended: stop loss 73, take profit 25

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -12% |
| URANUS | 12-08 11:00 | $3.58 | -31% |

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

**Alert scorecard** (4656 FOMO alerts logged, 100 bought; 1620 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4259 | -20% | -31% | 25% | +30% | -21% |
| 6 hours | 4094 | -37% | -56% | 19% | -36% | -37% |
| 24 hours | 3750 | -37% | -74% | 14% | -3% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1682 | -14% | -22% | 27% |
| 1 hour | Not trending | 2577 | -23% | -41% | 24% |
| 1 hour | Graduated | 3322 | -10% | -19% | 29% |
| 1 hour | Still bonding | 937 | -52% | -100% | 10% |
| 6 hours | Trending | 1608 | -31% | -45% | 20% |
| 6 hours | Not trending | 2486 | -40% | -65% | 19% |
| 6 hours | Graduated | 3183 | -28% | -41% | 23% |
| 6 hours | Still bonding | 911 | -67% | -100% | 6% |
| 24 hours | Trending | 1478 | -30% | -67% | 16% |
| 24 hours | Not trending | 2272 | -42% | -79% | 13% |
| 24 hours | Graduated | 2947 | -31% | -62% | 16% |
| 24 hours | Still bonding | 803 | -60% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1635 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2624 | -26% | -44% | 21% |
| 6 hours | Copycat | 1592 | -25% | -38% | 25% |
| 6 hours | Not copycat | 2502 | -44% | -69% | 16% |
| 24 hours | Copycat | 1505 | -27% | -66% | 14% |
| 24 hours | Not copycat | 2245 | -44% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1620 | -20% | -35% | +1083% | -70% | -58% | -86% |
| skip: only … top traders still holding | 1466 | -40% | -68% | -55% | -81% | -48% | -87% |
| skip: top traders already selling | 1239 | -24% | -42% | -41% | -70% | -48% | -83% |
| skip: coin is … min old | 855 | -6% | -10% | -17% | -26% | -24% | -53% |
| skip: market cap $… outside range | 416 | -4% | -2% | -4% | -3% | -14% | -13% |
| skip: liquidity only $… | 233 | +5% | -100% | -48% | -100% | -35% | -100% |
| skip: top traders only bought $… | 156 | -18% | -5% | -19% | -9% | -25% | -28% |
| skip: no DEX Screener price yet | 125 | - | - | - | - | - | - |
| skip: already holding it | 38 | +42% | -30% | -44% | -76% | +18% | -92% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -77% | -87% |
| skip: already up …% since the alert | 9 | +6% | -51% | -83% | -89% | -92% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
