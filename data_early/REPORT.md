# Paper-trading scoreboard

Updated 2026-12-03 23:45 UTC. Fake money only.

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

**Alert scorecard** (768 FOMO alerts logged, 15 bought; 213 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 662 | -17% | -23% | 28% | -17% | -17% |
| 6 hours | 443 | -34% | -41% | 27% | -78% | -33% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 292 | -16% | -20% | 26% |
| 1 hour | Not trending | 370 | -18% | -29% | 29% |
| 1 hour | Graduated | 559 | -8% | -18% | 30% |
| 1 hour | Still bonding | 103 | -68% | -100% | 17% |
| 6 hours | Trending | 195 | -31% | -37% | 27% |
| 6 hours | Not trending | 248 | -37% | -45% | 27% |
| 6 hours | Graduated | 378 | -24% | -29% | 31% |
| 6 hours | Still bonding | 65 | -92% | -100% | 2% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 282 | +2% | -19% | 28% |
| 1 hour | Not copycat | 380 | -31% | -26% | 28% |
| 6 hours | Copycat | 192 | -35% | -49% | 23% |
| 6 hours | Not copycat | 251 | -33% | -33% | 30% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 217 | -22% | -57% | -46% | -65% | - | - |
| skip: under … FOMO traders | 213 | -17% | -39% | +12993% | -69% | - | - |
| skip: top traders already selling | 208 | -26% | -44% | -48% | -73% | - | - |
| skip: coin is … min old | 154 | -6% | -6% | -20% | -27% | - | - |
| skip: market cap $… outside range | 104 | -4% | -1% | +3% | +5% | - | - |
| skip: liquidity only $… | 39 | -59% | -100% | -87% | -100% | - | - |
| skip: top traders only bought $… | 19 | -3% | +2% | -5% | +1% | - | - |
| skip: no DEX Screener price yet | 6 | - | - | - | - | - | - |
| skip: already holding it | 3 | +41% | +59% | -88% | -88% | - | - |
| skip: bought it recently | 2 | -18% | -18% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
