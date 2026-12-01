# Paper-trading scoreboard

Updated 2026-12-01 16:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $32.51 (-35.0%) = cash $32.51 + open coins $0.00 (started $50.00)
- Closed trades: 22 | wins 4 | open 0
- Profit: -$17.49 | average win +$4.58 | average loss -$1.99
- Profit without the single best trade: -$23.23
- How trades ended: stop loss 18, take profit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 21:25 | Winston | -$1.06 | stop loss (-45%) |
| 11-30 21:25 | geeg | +$5.74 | take profit (+261%) |
| 11-30 21:20 | PQCWALLET | -$1.25 | stop loss (-55%) |
| 12-01 00:10 | 🟢 | -$1.14 | stop loss (-45%) |
| 11-30 23:25 | XORA | -$2.00 | stop loss (-81%) |
| 11-30 23:05 | MOG | -$1.17 | stop loss (-46%) |
| 11-30 23:35 | Uribo | -$1.15 | stop loss (-49%) |
| 12-01 02:40 | pork | -$0.95 | stop loss (-43%) |
| 12-01 03:40 | LMSM | -$0.97 | stop loss (-44%) |
| 12-01 02:25 | Hanami | -$1.26 | stop loss (-58%) |

**Alert scorecard** (1503 FOMO alerts logged, 22 bought; 200 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1310 | -31% | -41% | 21% | -24% | -31% |
| 6 hours | 1199 | -48% | -76% | 16% | -70% | -48% |
| 24 hours | 708 | -53% | -84% | 11% | -91% | -53% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 584 | -24% | -32% | 23% |
| 1 hour | Not trending | 723 | -37% | -53% | 19% |
| 1 hour | Graduated | 1047 | -19% | -26% | 25% |
| 1 hour | Still bonding | 262 | -80% | -100% | 6% |
| 6 hours | Trending | 526 | -44% | -70% | 17% |
| 6 hours | Not trending | 669 | -52% | -80% | 15% |
| 6 hours | Graduated | 961 | -42% | -65% | 19% |
| 6 hours | Still bonding | 237 | -77% | -100% | 4% |
| 24 hours | Trending | 330 | -44% | -85% | 12% |
| 24 hours | Not trending | 374 | -61% | -84% | 10% |
| 24 hours | Graduated | 632 | -50% | -82% | 11% |
| 24 hours | Still bonding | 75 | -79% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 336 | -15% | -33% | 19% |
| 1 hour | Not copycat | 974 | -36% | -46% | 22% |
| 6 hours | Copycat | 313 | -41% | -77% | 16% |
| 6 hours | Not copycat | 886 | -51% | -75% | 16% |
| 24 hours | Copycat | 179 | -51% | -85% | 11% |
| 24 hours | Not copycat | 529 | -54% | -84% | 11% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 569 | -30% | -36% | -51% | -76% | -51% | -83% |
| skip: top traders already selling | 349 | -42% | -51% | -64% | -76% | -74% | -88% |
| skip: only … top traders still holding | 319 | -27% | -73% | -31% | -86% | -27% | -87% |
| skip: coin is … min old | 146 | -11% | -9% | -31% | -25% | -41% | -53% |
| skip: liquidity only $… | 97 | -81% | -100% | -85% | -100% | -82% | -100% |
| skip: market cap $… outside range | 58 | +3% | +1% | -28% | +0% | -46% | -100% |
| skip: no DEX Screener price yet | 55 | - | - | - | - | - | - |
| skip: top traders only bought $… | 43 | -33% | -17% | -41% | -97% | -11% | +4% |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -83% | -83% |
| skip: bet $… is under the $… minimum buy | 15 | -37% | -60% | -51% | -66% | - | - |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | - | - |
| skip: already up …% since the alert | 1 | -91% | -91% | -87% | -87% | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | -50% | -50% | - | - |

## Coinbase trend rules

- Not started yet.
