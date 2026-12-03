# Paper-trading scoreboard

Updated 2026-12-03 13:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $105.76 (+5.8%) = cash $93.01 + open coins $12.75 (started $100.00)
- Closed trades: 3 | wins 1 | open 2
- Profit: +$5.69 | average win +$11.52 | average loss -$2.92
- Profit without the single best trade: -$5.83
- How trades ended: stop loss 2, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BPAD | 12-03 13:30 | $6.34 | -13% |
| EWGqAdHA | 12-03 13:50 | $6.34 | +15% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 08:00 | PQSOL | -$2.67 | stop loss (-43%) |
| 12-03 11:45 | QAL | +$11.52 | take profit (+203%) |
| 12-03 11:50 | PRUNCE | -$3.16 | stop loss (-53%) |

**Alert scorecard** (311 FOMO alerts logged, 5 bought; 95 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 245 | -20% | -20% | 30% | -18% | -20% |
| 6 hours | 126 | -10% | -23% | 37% | -91% | -9% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 122 | -19% | -20% | 27% |
| 1 hour | Not trending | 123 | -21% | -17% | 33% |
| 1 hour | Graduated | 217 | -11% | -14% | 33% |
| 1 hour | Still bonding | 28 | -87% | -100% | 4% |
| 6 hours | Trending | 64 | -14% | -24% | 41% |
| 6 hours | Not trending | 62 | -6% | -23% | 34% |
| 6 hours | Graduated | 119 | -5% | -20% | 39% |
| 6 hours | Still bonding | 7 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 92 | -14% | -21% | 32% |
| 1 hour | Not copycat | 153 | -24% | -19% | 29% |
| 6 hours | Copycat | 45 | -12% | -37% | 33% |
| 6 hours | Not copycat | 81 | -9% | -19% | 40% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 95 | -1% | -33% | -15% | -45% | - | - |
| skip: only … top traders still holding | 80 | -24% | -26% | +9% | -17% | - | - |
| skip: top traders already selling | 69 | -33% | -56% | -17% | -37% | - | - |
| skip: market cap $… outside range | 67 | -4% | -2% | +8% | +13% | - | - |
| skip: coin is … min old | 64 | -4% | -14% | -14% | -22% | - | - |
| skip: liquidity only $… | 16 | -78% | -100% | -89% | -100% | - | - |
| skip: no DEX Screener price yet | 5 | - | - | - | - | - | - |
| skip: top traders only bought $… | 5 | +1% | +1% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
