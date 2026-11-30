# Paper-trading scoreboard

Updated 2026-11-30 20:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.19 (-29.6%) = cash $32.88 + open coins $2.31 (started $50.00)
- Closed trades: 10 | wins 2 | open 1
- Profit: -$15.02 | average win +$4.44 | average loss -$2.99
- Profit without the single best trade: -$20.01
- How trades ended: stop loss 8, take profit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Winston | 11-30 20:20 | $2.10 | +11% |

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

**Alert scorecard** (924 FOMO alerts logged, 11 bought; 73 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 809 | -26% | -37% | 23% | -33% | -26% |
| 6 hours | 629 | -42% | -76% | 17% | -67% | -41% |
| 24 hours | 189 | -47% | -77% | 14% | -97% | -46% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 363 | -21% | -31% | 24% |
| 1 hour | Not trending | 443 | -31% | -45% | 22% |
| 1 hour | Graduated | 689 | -17% | -27% | 26% |
| 1 hour | Still bonding | 119 | -79% | -100% | 4% |
| 6 hours | Trending | 291 | -41% | -76% | 16% |
| 6 hours | Not trending | 334 | -42% | -76% | 18% |
| 6 hours | Graduated | 563 | -39% | -70% | 18% |
| 6 hours | Still bonding | 65 | -67% | -100% | 5% |
| 24 hours | Trending | 71 | -56% | -77% | 6% |
| 24 hours | Not trending | 114 | -40% | -78% | 19% |
| 24 hours | Graduated | 166 | -44% | -74% | 14% |
| 24 hours | Still bonding | 22 | -69% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 214 | -0% | -30% | 22% |
| 1 hour | Not copycat | 595 | -36% | -42% | 23% |
| 6 hours | Copycat | 142 | -20% | -75% | 18% |
| 6 hours | Not copycat | 487 | -48% | -76% | 17% |
| 24 hours | Copycat | 63 | -28% | -77% | 14% |
| 24 hours | Not copycat | 126 | -56% | -79% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 442 | -26% | -31% | -48% | -72% | -58% | -81% |
| skip: top traders already selling | 168 | -56% | -64% | -65% | -81% | -74% | -80% |
| skip: only … top traders still holding | 154 | +3% | -70% | +5% | -84% | +27% | -64% |
| skip: coin is … min old | 70 | -15% | -6% | -33% | -27% | -44% | -58% |
| skip: liquidity only $… | 53 | -78% | -100% | -83% | -100% | -79% | -100% |
| skip: top traders only bought $… | 31 | -32% | -12% | +40% | -10% | -22% | -10% |
| skip: no DEX Screener price yet | 30 | - | - | - | - | - | - |
| skip: market cap $… outside range | 26 | +12% | +17% | +20% | +8% | +69% | +28% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | - | - |
| skip: already holding it | 3 | +3% | +3% | -18% | -18% | - | - |
| skip: big-name copycat (…) | 1 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
