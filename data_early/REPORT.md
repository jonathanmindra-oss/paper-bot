# Paper-trading scoreboard

Updated 2026-12-03 21:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $90.17 (-9.8%) = cash $90.17 + open coins $0.00 (started $100.00)
- Closed trades: 14 | wins 3 | open 0
- Profit: -$9.83 | average win +$10.89 | average loss -$3.86
- Profit without the single best trade: -$22.47
- How trades ended: stop loss 11, take profit 3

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

**Alert scorecard** (662 FOMO alerts logged, 14 bought; 170 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 557 | -17% | -22% | 27% | -52% | -16% |
| 6 hours | 351 | -27% | -31% | 32% | -78% | -26% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 245 | -19% | -20% | 25% |
| 1 hour | Not trending | 312 | -15% | -25% | 29% |
| 1 hour | Graduated | 474 | -7% | -18% | 30% |
| 1 hour | Still bonding | 83 | -72% | -100% | 14% |
| 6 hours | Trending | 161 | -26% | -28% | 30% |
| 6 hours | Not trending | 190 | -28% | -33% | 33% |
| 6 hours | Graduated | 307 | -18% | -20% | 36% |
| 6 hours | Still bonding | 44 | -92% | -100% | 2% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 234 | +1% | -18% | 28% |
| 1 hour | Not copycat | 323 | -30% | -26% | 27% |
| 6 hours | Copycat | 139 | -26% | -37% | 29% |
| 6 hours | Not copycat | 212 | -28% | -23% | 33% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 195 | -21% | -50% | -32% | -47% | - | - |
| skip: under … FOMO traders | 170 | -14% | -40% | +15307% | -57% | - | - |
| skip: top traders already selling | 162 | -25% | -53% | -42% | -68% | - | - |
| skip: coin is … min old | 135 | -4% | -5% | -20% | -31% | - | - |
| skip: market cap $… outside range | 100 | -4% | -2% | +4% | +5% | - | - |
| skip: liquidity only $… | 28 | -74% | -100% | -85% | -100% | - | - |
| skip: top traders only bought $… | 17 | +2% | -0% | -4% | +16% | - | - |
| skip: no DEX Screener price yet | 6 | - | - | - | - | - | - |
| skip: already holding it | 2 | -38% | -38% | -88% | -88% | - | - |
| skip: bought it recently | 2 | - | - | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
