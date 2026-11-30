# Paper-trading scoreboard

Updated 2026-11-30 20:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $37.03 (-25.9%) = cash $34.04 + open coins $2.99 (started $50.00)
- Closed trades: 11 | wins 3 | open 2
- Profit: -$11.32 | average win +$4.19 | average loss -$2.99
- Profit without the single best trade: -$16.31
- How trades ended: stop loss 8, take profit 3

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| DOG | 11-30 20:35 | $2.32 | -32% |
| Winston | 11-30 20:45 | $2.32 | -39% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |
| 11-30 04:55 | Peepleware | -$2.39 | stop loss (-51%) |
| 11-30 04:20 | Calloor | -$3.80 | stop loss (-82%) |
| 11-30 05:55 | NPC | +$3.88 | take profit (+102%) |
| 11-30 14:45 | fuck | -$4.35 | stop loss (-100%) |
| 11-30 17:05 | FN∞ | -$1.30 | stop loss (-54%) |
| 11-30 19:40 | coin | -$1.17 | stop loss (-50%) |
| 11-30 19:55 | Arrow | -$1.87 | stop loss (-84%) |
| 11-30 20:35 | Winston | +$3.70 | take profit (+182%) |

**Alert scorecard** (946 FOMO alerts logged, 13 bought; 83 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 820 | -27% | -38% | 23% | -46% | -27% |
| 6 hours | 646 | -41% | -75% | 17% | -71% | -40% |
| 24 hours | 201 | -48% | -77% | 13% | -97% | -47% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 368 | -21% | -32% | 24% |
| 1 hour | Not trending | 449 | -32% | -47% | 22% |
| 1 hour | Graduated | 697 | -18% | -27% | 26% |
| 1 hour | Still bonding | 122 | -80% | -100% | 4% |
| 6 hours | Trending | 301 | -38% | -76% | 17% |
| 6 hours | Not trending | 341 | -43% | -76% | 18% |
| 6 hours | Graduated | 579 | -38% | -69% | 19% |
| 6 hours | Still bonding | 66 | -67% | -100% | 5% |
| 24 hours | Trending | 76 | -57% | -79% | 5% |
| 24 hours | Not trending | 121 | -42% | -77% | 18% |
| 24 hours | Graduated | 177 | -45% | -72% | 14% |
| 24 hours | Still bonding | 23 | -71% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 217 | -1% | -30% | 22% |
| 1 hour | Not copycat | 603 | -36% | -43% | 23% |
| 6 hours | Copycat | 152 | -18% | -75% | 19% |
| 6 hours | Not copycat | 494 | -48% | -76% | 17% |
| 24 hours | Copycat | 68 | -29% | -75% | 13% |
| 24 hours | Not copycat | 133 | -57% | -79% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 452 | -26% | -32% | -46% | -72% | -59% | -81% |
| skip: top traders already selling | 178 | -56% | -64% | -65% | -81% | -74% | -80% |
| skip: only … top traders still holding | 156 | +2% | -70% | +4% | -84% | +22% | -70% |
| skip: coin is … min old | 73 | -15% | -6% | -32% | -26% | -43% | -57% |
| skip: liquidity only $… | 54 | -79% | -100% | -83% | -100% | -79% | -100% |
| skip: top traders only bought $… | 33 | -32% | -12% | +40% | -10% | -22% | -10% |
| skip: no DEX Screener price yet | 30 | - | - | - | - | - | - |
| skip: market cap $… outside range | 27 | +9% | +9% | +20% | +8% | +69% | +28% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 4 | +3% | +3% | -18% | -18% | - | - |
| skip: big-name copycat (…) | 1 | -50% | -50% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
