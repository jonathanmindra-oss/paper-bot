# Paper-trading scoreboard

Updated 2026-12-01 06:55 UTC. Fake money only.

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

**Alert scorecard** (1275 FOMO alerts logged, 22 bought; 159 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1131 | -30% | -41% | 21% | -24% | -30% |
| 6 hours | 1049 | -47% | -77% | 16% | -70% | -47% |
| 24 hours | 527 | -61% | -82% | 9% | -90% | -61% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 512 | -23% | -33% | 22% |
| 1 hour | Not trending | 616 | -36% | -51% | 19% |
| 1 hour | Graduated | 920 | -19% | -27% | 24% |
| 1 hour | Still bonding | 210 | -78% | -100% | 7% |
| 6 hours | Trending | 477 | -44% | -72% | 17% |
| 6 hours | Not trending | 568 | -50% | -80% | 15% |
| 6 hours | Graduated | 861 | -41% | -65% | 19% |
| 6 hours | Still bonding | 187 | -77% | -100% | 4% |
| 24 hours | Trending | 245 | -62% | -85% | 7% |
| 24 hours | Not trending | 278 | -60% | -80% | 10% |
| 24 hours | Graduated | 471 | -59% | -80% | 8% |
| 24 hours | Still bonding | 55 | -76% | -100% | 11% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 302 | -13% | -33% | 19% |
| 1 hour | Not copycat | 829 | -36% | -45% | 21% |
| 6 hours | Copycat | 285 | -40% | -77% | 16% |
| 6 hours | Not copycat | 764 | -50% | -76% | 16% |
| 24 hours | Copycat | 133 | -56% | -81% | 8% |
| 24 hours | Not copycat | 394 | -63% | -83% | 9% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 528 | -29% | -34% | -48% | -73% | -65% | -82% |
| skip: top traders already selling | 305 | -43% | -51% | -66% | -78% | -81% | -87% |
| skip: only … top traders still holding | 242 | -21% | -76% | -19% | -85% | -44% | -87% |
| skip: coin is … min old | 110 | -15% | -9% | -30% | -22% | -41% | -53% |
| skip: liquidity only $… | 75 | -77% | -100% | -88% | -100% | -87% | -100% |
| skip: no DEX Screener price yet | 47 | - | - | - | - | - | - |
| skip: top traders only bought $… | 40 | -34% | -17% | -41% | -97% | -4% | +4% |
| skip: market cap $… outside range | 34 | +4% | +0% | -32% | -1% | +32% | -6% |
| skip: already holding it | 15 | -16% | -38% | -51% | -59% | -83% | -83% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | - | - |
| skip: already up …% since the alert | 1 | -91% | -91% | - | - | - | - |
| skip: bet $… is under the $… minimum buy | 1 | +78% | +78% | - | - | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | -50% | -50% | - | - |

## Coinbase trend rules

- Not started yet.
