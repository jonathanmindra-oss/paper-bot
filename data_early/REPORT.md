# Paper-trading scoreboard

Updated 2026-12-01 03:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $32.65 (-34.7%) = cash $31.34 + open coins $1.31 (started $50.00)
- Closed trades: 21 | wins 4 | open 1
- Profit: -$16.52 | average win +$4.58 | average loss -$2.05
- Profit without the single best trade: -$22.26
- How trades ended: stop loss 17, take profit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| LMSM | 12-01 01:55 | $2.14 | -38% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 21:05 | DOG | -$0.96 | stop loss (-40%) |
| 11-30 21:25 | Winston | -$1.06 | stop loss (-45%) |
| 11-30 21:25 | geeg | +$5.74 | take profit (+261%) |
| 11-30 21:20 | PQCWALLET | -$1.25 | stop loss (-55%) |
| 12-01 00:10 | 🟢 | -$1.14 | stop loss (-45%) |
| 11-30 23:25 | XORA | -$2.00 | stop loss (-81%) |
| 11-30 23:05 | MOG | -$1.17 | stop loss (-46%) |
| 11-30 23:35 | Uribo | -$1.15 | stop loss (-49%) |
| 12-01 02:40 | pork | -$0.95 | stop loss (-43%) |
| 12-01 02:25 | Hanami | -$1.26 | stop loss (-58%) |

**Alert scorecard** (1220 FOMO alerts logged, 22 bought; 132 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1074 | -29% | -40% | 21% | -24% | -29% |
| 6 hours | 896 | -46% | -78% | 18% | -71% | -46% |
| 24 hours | 429 | -58% | -81% | 10% | -95% | -57% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 494 | -24% | -33% | 22% |
| 1 hour | Not trending | 577 | -34% | -51% | 20% |
| 1 hour | Graduated | 885 | -19% | -27% | 24% |
| 1 hour | Still bonding | 188 | -77% | -100% | 7% |
| 6 hours | Trending | 405 | -41% | -75% | 19% |
| 6 hours | Not trending | 487 | -51% | -83% | 16% |
| 6 hours | Graduated | 746 | -39% | -69% | 21% |
| 6 hours | Still bonding | 149 | -82% | -100% | 3% |
| 24 hours | Trending | 196 | -61% | -86% | 8% |
| 24 hours | Not trending | 229 | -55% | -79% | 12% |
| 24 hours | Graduated | 388 | -57% | -80% | 10% |
| 24 hours | Still bonding | 40 | -70% | -100% | 12% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 292 | -11% | -32% | 20% |
| 1 hour | Not copycat | 782 | -36% | -46% | 22% |
| 6 hours | Copycat | 255 | -40% | -80% | 17% |
| 6 hours | Not copycat | 641 | -49% | -77% | 18% |
| 24 hours | Copycat | 112 | -50% | -79% | 9% |
| 24 hours | Not copycat | 317 | -61% | -84% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 501 | -28% | -34% | -47% | -73% | -66% | -83% |
| skip: top traders already selling | 287 | -45% | -54% | -67% | -82% | -79% | -86% |
| skip: only … top traders still holding | 217 | -15% | -75% | -17% | -85% | -24% | -81% |
| skip: coin is … min old | 106 | -14% | -8% | -33% | -27% | -40% | -51% |
| skip: liquidity only $… | 71 | -76% | -100% | -87% | -100% | -82% | -100% |
| skip: no DEX Screener price yet | 47 | - | - | - | - | - | - |
| skip: top traders only bought $… | 39 | -34% | -19% | -40% | -100% | -5% | +0% |
| skip: market cap $… outside range | 32 | +4% | +1% | -36% | -31% | +32% | -6% |
| skip: already holding it | 15 | -14% | -43% | -45% | -88% | -95% | -95% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 5 | -43% | -43% | - | - | - | - |
| skip: already up …% since the alert | 1 | -91% | -91% | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | -50% | -50% | - | - |

## Coinbase trend rules

- Not started yet.
