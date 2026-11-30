# Paper-trading scoreboard

Updated 2026-11-30 20:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $34.98 (-30.0%) = cash $34.98 + open coins $0.00 (started $50.00)
- Closed trades: 10 | wins 2 | open 0
- Profit: -$15.02 | average win +$4.44 | average loss -$2.99
- Profit without the single best trade: -$20.01
- How trades ended: stop loss 8, take profit 2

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
| 11-30 19:40 | coin | -$1.17 | stop loss (-50%) |
| 11-30 19:55 | Arrow | -$1.87 | stop loss (-84%) |

**Alert scorecard** (910 FOMO alerts logged, 10 bought; 67 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 802 | -26% | -37% | 23% | -33% | -26% |
| 6 hours | 620 | -43% | -75% | 17% | -67% | -43% |
| 24 hours | 185 | -46% | -77% | 14% | -97% | -46% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 363 | -21% | -31% | 24% |
| 1 hour | Not trending | 436 | -31% | -45% | 22% |
| 1 hour | Graduated | 684 | -17% | -27% | 26% |
| 1 hour | Still bonding | 117 | -79% | -100% | 4% |
| 6 hours | Trending | 287 | -46% | -76% | 15% |
| 6 hours | Not trending | 329 | -41% | -75% | 19% |
| 6 hours | Graduated | 555 | -41% | -69% | 18% |
| 6 hours | Still bonding | 64 | -66% | -100% | 5% |
| 24 hours | Trending | 70 | -56% | -76% | 6% |
| 24 hours | Not trending | 112 | -40% | -79% | 20% |
| 24 hours | Graduated | 163 | -43% | -75% | 15% |
| 24 hours | Still bonding | 22 | -69% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 213 | -0% | -30% | 23% |
| 1 hour | Not copycat | 589 | -35% | -42% | 24% |
| 6 hours | Copycat | 138 | -20% | -75% | 17% |
| 6 hours | Not copycat | 482 | -50% | -76% | 17% |
| 24 hours | Copycat | 62 | -27% | -77% | 15% |
| 24 hours | Not copycat | 123 | -56% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 436 | -26% | -31% | -52% | -72% | -58% | -81% |
| skip: top traders already selling | 163 | -56% | -65% | -65% | -81% | -74% | -80% |
| skip: only … top traders still holding | 148 | +4% | -70% | +6% | -84% | +29% | -70% |
| skip: coin is … min old | 70 | -15% | -6% | -33% | -27% | -42% | -58% |
| skip: liquidity only $… | 52 | -77% | -100% | -83% | -100% | -79% | -100% |
| skip: top traders only bought $… | 31 | -32% | -12% | +40% | -10% | -22% | -10% |
| skip: no DEX Screener price yet | 30 | - | - | - | - | - | - |
| skip: market cap $… outside range | 26 | +13% | +17% | +20% | +8% | +69% | +28% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 2 | +3% | +3% | -18% | -18% | - | - |
| skip: big-name copycat (…) | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
