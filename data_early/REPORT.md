# Paper-trading scoreboard

Updated 2026-11-30 19:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $37.99 (-24.0%) = cash $35.74 + open coins $2.25 (started $50.00)
- Closed trades: 8 | wins 2 | open 1
- Profit: -$11.98 | average win +$4.44 | average loss -$3.48
- Profit without the single best trade: -$16.97
- How trades ended: stop loss 6, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| coin | 11-30 19:35 | $2.28 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |
| 11-30 04:55 | Peepleware | -$2.39 | stop loss (-51%) |
| 11-30 04:20 | Calloor | -$3.80 | stop loss (-82%) |
| 11-30 05:55 | NPC | +$3.88 | take profit (+102%) |
| 11-30 14:45 | fuck | -$4.35 | stop loss (-100%) |
| 11-30 17:05 | FN∞ | -$1.30 | stop loss (-54%) |

**Alert scorecard** (884 FOMO alerts logged, 9 bought; 57 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 788 | -25% | -37% | 24% | -33% | -25% |
| 6 hours | 612 | -43% | -75% | 17% | -67% | -43% |
| 24 hours | 165 | -44% | -78% | 16% | -97% | -43% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 359 | -20% | -31% | 24% |
| 1 hour | Not trending | 426 | -30% | -43% | 23% |
| 1 hour | Graduated | 678 | -17% | -27% | 27% |
| 1 hour | Still bonding | 109 | -77% | -100% | 5% |
| 6 hours | Trending | 286 | -46% | -76% | 15% |
| 6 hours | Not trending | 322 | -41% | -75% | 19% |
| 6 hours | Graduated | 547 | -41% | -69% | 18% |
| 6 hours | Still bonding | 64 | -66% | -100% | 5% |
| 24 hours | Trending | 61 | -54% | -73% | 7% |
| 24 hours | Not trending | 101 | -37% | -79% | 22% |
| 24 hours | Graduated | 143 | -40% | -71% | 17% |
| 24 hours | Still bonding | 22 | -69% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 210 | +1% | -29% | 23% |
| 1 hour | Not copycat | 578 | -35% | -42% | 24% |
| 6 hours | Copycat | 138 | -20% | -75% | 17% |
| 6 hours | Not copycat | 474 | -50% | -76% | 17% |
| 24 hours | Copycat | 52 | -20% | -78% | 17% |
| 24 hours | Not copycat | 113 | -55% | -78% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 426 | -24% | -29% | -52% | -72% | -55% | -81% |
| skip: top traders already selling | 154 | -55% | -65% | -65% | -81% | -74% | -83% |
| skip: only … top traders still holding | 143 | +8% | -69% | +6% | -84% | +29% | -70% |
| skip: coin is … min old | 70 | -16% | -6% | -33% | -27% | -41% | -58% |
| skip: liquidity only $… | 48 | -77% | -100% | -87% | -100% | -79% | -100% |
| skip: top traders only bought $… | 31 | -33% | -21% | +40% | -10% | -22% | -22% |
| skip: market cap $… outside range | 25 | +13% | +17% | +20% | +8% | +69% | +28% |
| skip: no DEX Screener price yet | 25 | - | - | - | - | - | - |
| skip: too big too young | 8 | -51% | -100% | - | - | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |

## Coinbase trend rules

- Not started yet.
