# Paper-trading scoreboard

Updated 2026-12-08 19:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $49.60 (-50.4%) = cash $41.95 + open coins $7.65 (started $100.00)
- Closed trades: 96 | wins 24 | open 3
- Profit: -$47.87 | average win +$6.03 | average loss -$2.67
- Profit without the single best trade: -$60.51
- How trades ended: stop loss 72, take profit 24

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -25% |
| URANUS | 12-08 11:00 | $3.58 | -19% |
| seih88Pk | 12-08 19:00 | $3.13 | -31% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-07 23:00 | PERIJOVE | -$1.85 | stop loss (-47%) |
| 12-08 02:30 | XStrategy | +$3.64 | take profit (+105%) |
| 12-08 01:50 | ballhog | +$3.89 | take profit (+112%) |
| 12-08 02:00 | CALLHOUSE | -$2.55 | stop loss (-65%) |
| 12-08 04:45 | T37 | -$1.80 | stop loss (-45%) |
| 12-08 08:25 | USFF | -$3.79 | stop loss (-99%) |
| 12-08 16:30 | ICG | -$2.13 | stop loss (-59%) |
| 12-08 17:20 | SHIPORDIE | -$2.06 | stop loss (-59%) |
| 12-08 17:35 | 401k | -$2.08 | stop loss (-62%) |
| 12-08 18:50 | ECCHI | -$1.33 | stop loss (-40%) |

**Alert scorecard** (4506 FOMO alerts logged, 99 bought; 1562 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4132 | -19% | -31% | 25% | +29% | -21% |
| 6 hours | 4020 | -37% | -56% | 19% | -34% | -37% |
| 24 hours | 3559 | -37% | -73% | 14% | -3% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1622 | -14% | -21% | 27% |
| 1 hour | Not trending | 2510 | -23% | -41% | 24% |
| 1 hour | Graduated | 3211 | -10% | -18% | 29% |
| 1 hour | Still bonding | 921 | -51% | -100% | 10% |
| 6 hours | Trending | 1589 | -31% | -45% | 20% |
| 6 hours | Not trending | 2431 | -41% | -65% | 19% |
| 6 hours | Graduated | 3139 | -29% | -41% | 23% |
| 6 hours | Still bonding | 881 | -67% | -100% | 6% |
| 24 hours | Trending | 1393 | -29% | -66% | 16% |
| 24 hours | Not trending | 2166 | -43% | -79% | 13% |
| 24 hours | Graduated | 2792 | -31% | -62% | 16% |
| 24 hours | Still bonding | 767 | -59% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1602 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2530 | -26% | -44% | 21% |
| 6 hours | Copycat | 1575 | -27% | -39% | 25% |
| 6 hours | Not copycat | 2445 | -44% | -69% | 16% |
| 24 hours | Copycat | 1417 | -27% | -66% | 14% |
| 24 hours | Not copycat | 2142 | -44% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1562 | -20% | -36% | +1127% | -69% | -60% | -86% |
| skip: only … top traders still holding | 1437 | -40% | -68% | -55% | -81% | -48% | -88% |
| skip: top traders already selling | 1194 | -24% | -42% | -42% | -71% | -49% | -82% |
| skip: coin is … min old | 813 | -6% | -10% | -16% | -25% | -24% | -52% |
| skip: market cap $… outside range | 406 | -3% | -2% | -5% | -3% | -13% | -13% |
| skip: liquidity only $… | 228 | +9% | -100% | -47% | -100% | -32% | -100% |
| skip: top traders only bought $… | 149 | -19% | -5% | -19% | -9% | -24% | -27% |
| skip: no DEX Screener price yet | 114 | - | - | - | - | - | - |
| skip: already holding it | 38 | +45% | -23% | -44% | -76% | -2% | -92% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -77% | -87% |
| skip: already up …% since the alert | 9 | +10% | -58% | -83% | -89% | -91% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
