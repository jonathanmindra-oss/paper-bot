# Paper-trading scoreboard

Updated 2026-12-04 01:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $92.88 (-7.1%) = cash $92.88 + open coins $0.00 (started $100.00)
- Closed trades: 16 | wins 4 | open 0
- Profit: -$7.12 | average win +$9.94 | average loss -$3.91
- Profit without the single best trade: -$19.76
- How trades ended: stop loss 12, take profit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 14:55 | LMEOW | -$3.02 | stop loss (-45%) |
| 12-03 15:55 | BCAT | -$3.72 | stop loss (-58%) |
| 12-03 17:30 | BITCOPE | -$2.77 | stop loss (-46%) |
| 12-03 19:40 | QOGE | -$4.22 | stop loss (-73%) |
| 12-03 20:45 | ClownFlare | -$4.67 | stop loss (-85%) |
| 12-03 20:55 | 8GG8S9iV | -$5.29 | stop loss (-96%) |
| 12-03 21:35 | BTC | -$3.90 | stop loss (-75%) |
| 12-03 21:35 | OPCAT | +$12.64 | take profit (+266%) |
| 12-03 22:20 | OPCAT | +$7.08 | take profit (+135%) |
| 12-04 00:40 | 4V8HWs74 | -$4.37 | stop loss (-74%) |

**Alert scorecard** (871 FOMO alerts logged, 16 bought; 229 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 769 | -20% | -25% | 28% | -20% | -20% |
| 6 hours | 525 | -34% | -41% | 28% | -80% | -33% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 328 | -18% | -21% | 25% |
| 1 hour | Not trending | 441 | -21% | -30% | 30% |
| 1 hour | Graduated | 640 | -9% | -19% | 30% |
| 1 hour | Still bonding | 129 | -71% | -100% | 16% |
| 6 hours | Trending | 232 | -32% | -39% | 28% |
| 6 hours | Not trending | 293 | -34% | -42% | 28% |
| 6 hours | Graduated | 446 | -25% | -31% | 31% |
| 6 hours | Still bonding | 79 | -82% | -100% | 10% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 344 | -3% | -20% | 29% |
| 1 hour | Not copycat | 425 | -33% | -30% | 27% |
| 6 hours | Copycat | 225 | -34% | -46% | 23% |
| 6 hours | Not copycat | 300 | -33% | -37% | 32% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: top traders already selling | 258 | -26% | -41% | -49% | -73% | - | - |
| skip: only … top traders still holding | 241 | -27% | -59% | -50% | -71% | - | - |
| skip: under … FOMO traders | 229 | -18% | -40% | +11912% | -73% | - | - |
| skip: coin is … min old | 164 | -6% | -10% | -16% | -20% | - | - |
| skip: market cap $… outside range | 113 | -4% | -1% | +3% | +5% | - | - |
| skip: liquidity only $… | 42 | -66% | -100% | -83% | -100% | - | - |
| skip: top traders only bought $… | 23 | -1% | +4% | -1% | +10% | - | - |
| skip: no DEX Screener price yet | 8 | - | - | - | - | - | - |
| skip: already holding it | 3 | +41% | +59% | -88% | -88% | - | - |
| skip: bought it recently | 2 | -18% | -18% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
