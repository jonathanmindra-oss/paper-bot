# Paper-trading scoreboard

Updated 2026-12-03 22:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $97.25 (-2.7%) = cash $97.25 + open coins $0.00 (started $100.00)
- Closed trades: 15 | wins 4 | open 0
- Profit: -$2.75 | average win +$9.94 | average loss -$3.86
- Profit without the single best trade: -$15.39
- How trades ended: stop loss 11, take profit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |
| 12-03 14:55 | LMEOW | -$3.02 | stop loss (-45%) |
| 12-03 15:55 | BCAT | -$3.72 | stop loss (-58%) |
| 12-03 17:30 | BITCOPE | -$2.77 | stop loss (-46%) |
| 12-03 19:40 | QOGE | -$4.22 | stop loss (-73%) |
| 12-03 20:45 | ClownFlare | -$4.67 | stop loss (-85%) |
| 12-03 20:55 | 8GG8S9iV | -$5.29 | stop loss (-96%) |
| 12-03 21:35 | BTC | -$3.90 | stop loss (-75%) |
| 12-03 21:35 | OPCAT | +$12.64 | take profit (+266%) |
| 12-03 22:20 | OPCAT | +$7.08 | take profit (+135%) |

**Alert scorecard** (716 FOMO alerts logged, 15 bought; 198 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 617 | -18% | -23% | 28% | -35% | -17% |
| 6 hours | 402 | -30% | -37% | 29% | -78% | -29% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 274 | -18% | -20% | 26% |
| 1 hour | Not trending | 343 | -18% | -29% | 29% |
| 1 hour | Graduated | 528 | -9% | -18% | 30% |
| 1 hour | Still bonding | 89 | -72% | -100% | 15% |
| 6 hours | Trending | 180 | -28% | -32% | 29% |
| 6 hours | Not trending | 222 | -32% | -40% | 30% |
| 6 hours | Graduated | 348 | -21% | -23% | 34% |
| 6 hours | Still bonding | 54 | -93% | -100% | 2% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 259 | +0% | -19% | 28% |
| 1 hour | Not copycat | 358 | -31% | -26% | 27% |
| 6 hours | Copycat | 163 | -29% | -39% | 26% |
| 6 hours | Not copycat | 239 | -31% | -31% | 31% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 206 | -23% | -54% | -41% | -59% | - | - |
| skip: under … FOMO traders | 198 | -16% | -40% | +13943% | -63% | - | - |
| skip: top traders already selling | 186 | -25% | -49% | -45% | -70% | - | - |
| skip: coin is … min old | 141 | -6% | -6% | -17% | -21% | - | - |
| skip: market cap $… outside range | 103 | -4% | -2% | +3% | +5% | - | - |
| skip: liquidity only $… | 35 | -70% | -100% | -85% | -100% | - | - |
| skip: top traders only bought $… | 18 | -4% | +3% | -5% | +1% | - | - |
| skip: no DEX Screener price yet | 6 | - | - | - | - | - | - |
| skip: already holding it | 3 | +11% | +11% | -88% | -88% | - | - |
| skip: bought it recently | 2 | -18% | -18% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
