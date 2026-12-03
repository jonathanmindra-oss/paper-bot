# Paper-trading scoreboard

Updated 2026-12-03 22:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $93.20 (-6.8%) = cash $84.76 + open coins $8.44 (started $100.00)
- Closed trades: 14 | wins 3 | open 1
- Profit: -$9.83 | average win +$10.89 | average loss -$3.86
- Profit without the single best trade: -$22.47
- How trades ended: stop loss 11, take profit 3

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| OPCAT | 12-03 22:10 | $5.41 | +57% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 14:00 | EWGqAdHA | -$6.10 | stop loss (-96%) |
| 12-03 14:40 | FLGt5PDh | +$8.51 | take profit (+147%) |
| 12-03 14:55 | LMEOW | -$3.02 | stop loss (-45%) |
| 12-03 15:55 | BCAT | -$3.72 | stop loss (-58%) |
| 12-03 17:30 | BITCOPE | -$2.77 | stop loss (-46%) |
| 12-03 19:40 | QOGE | -$4.22 | stop loss (-73%) |
| 12-03 20:45 | ClownFlare | -$4.67 | stop loss (-85%) |
| 12-03 20:55 | 8GG8S9iV | -$5.29 | stop loss (-96%) |
| 12-03 21:35 | BTC | -$3.90 | stop loss (-75%) |
| 12-03 21:35 | OPCAT | +$12.64 | take profit (+266%) |

**Alert scorecard** (691 FOMO alerts logged, 15 bought; 181 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 580 | -18% | -23% | 27% | -52% | -17% |
| 6 hours | 365 | -28% | -32% | 31% | -78% | -26% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 256 | -19% | -20% | 26% |
| 1 hour | Not trending | 324 | -17% | -26% | 28% |
| 1 hour | Graduated | 493 | -9% | -18% | 29% |
| 1 hour | Still bonding | 87 | -72% | -100% | 15% |
| 6 hours | Trending | 168 | -26% | -27% | 30% |
| 6 hours | Not trending | 197 | -29% | -33% | 32% |
| 6 hours | Graduated | 319 | -18% | -20% | 35% |
| 6 hours | Still bonding | 46 | -93% | -100% | 2% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 241 | -1% | -19% | 28% |
| 1 hour | Not copycat | 339 | -30% | -26% | 27% |
| 6 hours | Copycat | 145 | -27% | -37% | 28% |
| 6 hours | Not copycat | 220 | -28% | -24% | 33% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 203 | -24% | -53% | -34% | -50% | - | - |
| skip: under … FOMO traders | 181 | -15% | -40% | +14656% | -60% | - | - |
| skip: top traders already selling | 174 | -26% | -52% | -42% | -68% | - | - |
| skip: coin is … min old | 135 | -4% | -5% | -19% | -23% | - | - |
| skip: market cap $… outside range | 102 | -3% | -2% | +4% | +5% | - | - |
| skip: liquidity only $… | 32 | -74% | -100% | -86% | -100% | - | - |
| skip: top traders only bought $… | 18 | -5% | -0% | -5% | +1% | - | - |
| skip: no DEX Screener price yet | 6 | - | - | - | - | - | - |
| skip: already holding it | 3 | -38% | -38% | -88% | -88% | - | - |
| skip: bought it recently | 2 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
