# Paper-trading scoreboard

Updated 2026-11-30 01:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $45.98 (-8.0%) = cash $45.98 + open coins $0.00 (started $50.00)
- Closed trades: 3 | wins 1 | open 0
- Profit: -$4.02 | average win +$4.99 | average loss -$4.50
- Profit without the single best trade: -$9.01
- How trades ended: stop loss 2, take profit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |
| 11-30 01:30 | Paladin | +$4.99 | take profit (+126%) |

**Alert scorecard** (190 FOMO alerts logged, 3 bought; 174 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 162 | +17% | -20% | 28% | -3% | +18% |
| 6 hours | 106 | +6% | -67% | 19% | -97% | +8% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 61 | +12% | -16% | 26% |
| 1 hour | Not trending | 98 | +21% | -31% | 28% |
| 1 hour | Graduated | 132 | +30% | -12% | 31% |
| 1 hour | Still bonding | 29 | -39% | -100% | 10% |
| 6 hours | Trending | 31 | +22% | -43% | 16% |
| 6 hours | Not trending | 72 | +2% | -79% | 21% |
| 6 hours | Graduated | 84 | +16% | -47% | 21% |
| 6 hours | Still bonding | 22 | -35% | -100% | 9% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 69 | +74% | -19% | 25% |
| 1 hour | Not copycat | 93 | -24% | -27% | 30% |
| 6 hours | Copycat | 47 | +66% | -50% | 26% |
| 6 hours | Not copycat | 59 | -42% | -82% | 14% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 174 | -29% | -28% | -49% | -66% | - | - |
| skip: top traders already selling | 60 | -39% | -34% | -63% | -80% | - | - |
| skip: coin is … min old | 47 | -11% | -5% | -32% | -35% | - | - |
| skip: only … top traders still holding | 44 | +166% | -30% | +211% | -77% | - | - |
| skip: liquidity only $… | 20 | -71% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 7 | +7% | +5% | -14% | -13% | - | - |
| skip: market cap $… outside range | 6 | +31% | +25% | +36% | +8% | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
