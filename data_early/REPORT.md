# Paper-trading scoreboard

Updated 2026-12-08 12:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $62.28 (-37.7%) = cash $52.68 + open coins $9.60 (started $100.00)
- Closed trades: 92 | wins 24 | open 2
- Profit: -$40.27 | average win +$6.03 | average loss -$2.72
- Profit without the single best trade: -$52.91
- How trades ended: stop loss 68, take profit 24

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | +18% |
| URANUS | 12-08 11:00 | $3.58 | +55% |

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

**Alert scorecard** (4331 FOMO alerts logged, 94 bought; 1472 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3990 | -19% | -31% | 25% | +32% | -20% |
| 6 hours | 3923 | -37% | -56% | 19% | -34% | -37% |
| 24 hours | 3265 | -38% | -74% | 13% | -1% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1579 | -14% | -22% | 27% |
| 1 hour | Not trending | 2411 | -22% | -41% | 24% |
| 1 hour | Graduated | 3124 | -10% | -19% | 29% |
| 1 hour | Still bonding | 866 | -50% | -100% | 10% |
| 6 hours | Trending | 1552 | -31% | -45% | 20% |
| 6 hours | Not trending | 2371 | -40% | -65% | 19% |
| 6 hours | Graduated | 3081 | -29% | -41% | 23% |
| 6 hours | Still bonding | 842 | -66% | -100% | 6% |
| 24 hours | Trending | 1272 | -30% | -67% | 14% |
| 24 hours | Not trending | 1993 | -44% | -79% | 12% |
| 24 hours | Graduated | 2564 | -33% | -62% | 15% |
| 24 hours | Still bonding | 701 | -60% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1572 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2418 | -25% | -44% | 21% |
| 6 hours | Copycat | 1547 | -27% | -39% | 24% |
| 6 hours | Not copycat | 2376 | -43% | -69% | 16% |
| 24 hours | Copycat | 1273 | -30% | -66% | 12% |
| 24 hours | Not copycat | 1992 | -44% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1472 | -21% | -36% | +1174% | -69% | -60% | -86% |
| skip: only … top traders still holding | 1380 | -39% | -68% | -54% | -80% | -48% | -88% |
| skip: top traders already selling | 1154 | -24% | -42% | -42% | -71% | -54% | -82% |
| skip: coin is … min old | 787 | -6% | -10% | -17% | -26% | -25% | -53% |
| skip: market cap $… outside range | 394 | -3% | -2% | -5% | -3% | -14% | -13% |
| skip: liquidity only $… | 209 | +17% | -100% | -46% | -100% | -34% | -100% |
| skip: top traders only bought $… | 143 | -18% | -4% | -19% | -10% | -22% | -26% |
| skip: no DEX Screener price yet | 106 | - | - | - | - | - | - |
| skip: already holding it | 37 | +45% | -23% | -44% | -76% | +1% | -92% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -77% | -87% |
| skip: already up …% since the alert | 8 | +10% | -58% | -83% | -89% | -91% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
