# Paper-trading scoreboard

Updated 2026-11-30 05:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $42.34 (-15.3%) = cash $35.81 + open coins $6.53 (started $50.00)
- Closed trades: 5 | wins 1 | open 1
- Profit: -$10.21 | average win +$4.99 | average loss -$3.80
- Profit without the single best trade: -$15.20
- How trades ended: stop loss 4, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| NPC | 11-30 05:35 | $3.98 | +65% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |
| 11-30 04:55 | Peepleware | -$2.39 | stop loss (-51%) |
| 11-30 04:20 | Calloor | -$3.80 | stop loss (-82%) |

**Alert scorecard** (258 FOMO alerts logged, 6 bought; 247 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 227 | -1% | -30% | 25% | -9% | -1% |
| 6 hours | 165 | -12% | -66% | 21% | -97% | -11% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 79 | +0% | -19% | 27% |
| 1 hour | Not trending | 145 | -2% | -42% | 23% |
| 1 hour | Graduated | 179 | +15% | -19% | 30% |
| 1 hour | Still bonding | 47 | -62% | -100% | 6% |
| 6 hours | Trending | 58 | -14% | -55% | 16% |
| 6 hours | Not trending | 103 | -10% | -73% | 24% |
| 6 hours | Graduated | 131 | -2% | -45% | 24% |
| 6 hours | Still bonding | 33 | -55% | -100% | 6% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 75 | +64% | -19% | 24% |
| 1 hour | Not copycat | 152 | -33% | -42% | 26% |
| 6 hours | Copycat | 72 | +25% | -66% | 22% |
| 6 hours | Not copycat | 93 | -41% | -66% | 19% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 247 | -30% | -37% | -52% | -70% | - | - |
| skip: only … top traders still holding | 78 | +72% | -52% | +111% | -81% | - | - |
| skip: top traders already selling | 76 | -45% | -43% | -62% | -78% | - | - |
| skip: coin is … min old | 51 | -9% | -6% | -24% | -26% | - | - |
| skip: liquidity only $… | 26 | -79% | -100% | -84% | -100% | - | - |
| skip: top traders only bought $… | 9 | +5% | +1% | -5% | -12% | - | - |
| skip: market cap $… outside range | 7 | +19% | +2% | +33% | +14% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: already holding it | 2 | +47% | +47% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
