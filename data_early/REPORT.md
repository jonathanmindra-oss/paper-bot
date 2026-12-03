# Paper-trading scoreboard

Updated 2026-12-03 11:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $106.70 (+6.7%) = cash $103.01 + open coins $3.69 (started $100.00)
- Closed trades: 2 | wins 1 | open 1
- Profit: +$8.85 | average win +$11.52 | average loss -$2.67
- Profit without the single best trade: -$2.67
- How trades ended: stop loss 1, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PRUNCE | 12-03 11:40 | $5.84 | -37% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |

**Alert scorecard** (240 FOMO alerts logged, 3 bought; 76 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 193 | -19% | -20% | 28% | -84% | -19% |
| 6 hours | 27 | +16% | +5% | 56% | - | +16% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 96 | -21% | -20% | 24% |
| 1 hour | Not trending | 97 | -17% | -17% | 33% |
| 1 hour | Graduated | 174 | -11% | -16% | 32% |
| 1 hour | Still bonding | 19 | -91% | -100% | 0% |
| 6 hours | Trending | 17 | +18% | +0% | 53% |
| 6 hours | Not trending | 10 | +12% | +26% | 60% |
| 6 hours | Graduated | 26 | +20% | +5% | 58% |
| 6 hours | Still bonding | 1 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 66 | -11% | -30% | 35% |
| 1 hour | Not copycat | 127 | -23% | -19% | 25% |
| 6 hours | Copycat | 8 | -26% | -24% | 38% |
| 6 hours | Not copycat | 19 | +33% | +13% | 63% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 76 | +3% | -34% | -40% | -39% | - | - |
| skip: only … top traders still holding | 61 | -15% | -21% | +66% | +51% | - | - |
| skip: coin is … min old | 57 | -5% | -15% | -2% | -1% | - | - |
| skip: top traders already selling | 57 | -33% | -55% | -26% | -19% | - | - |
| skip: market cap $… outside range | 45 | -2% | -2% | - | - | - | - |
| skip: liquidity only $… | 11 | -89% | -100% | - | - | - | - |
| skip: no DEX Screener price yet | 4 | - | - | - | - | - | - |
| skip: top traders only bought $… | 2 | -10% | -10% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
