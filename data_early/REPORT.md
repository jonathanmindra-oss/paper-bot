# Paper-trading scoreboard

Updated 2026-12-04 03:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $98.62 (-1.4%) = cash $98.62 + open coins $0.00 (started $100.00)
- Closed trades: 17 | wins 5 | open 0
- Profit: -$1.38 | average win +$9.10 | average loss -$3.91
- Profit without the single best trade: -$14.02
- How trades ended: stop loss 12, take profit 5

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:55 | BCAT | -$3.72 | stop loss (-58%) |
| 12-03 17:30 | BITCOPE | -$2.77 | stop loss (-46%) |
| 12-03 19:40 | QOGE | -$4.22 | stop loss (-73%) |
| 12-03 20:45 | ClownFlare | -$4.67 | stop loss (-85%) |
| 12-03 20:55 | 8GG8S9iV | -$5.29 | stop loss (-96%) |
| 12-03 21:35 | BTC | -$3.90 | stop loss (-75%) |
| 12-03 21:35 | OPCAT | +$12.64 | take profit (+266%) |
| 12-03 22:20 | OPCAT | +$7.08 | take profit (+135%) |
| 12-04 00:40 | 4V8HWs74 | -$4.37 | stop loss (-74%) |
| 12-04 02:20 | MINECRAFT2 | +$5.74 | take profit (+107%) |

**Alert scorecard** (934 FOMO alerts logged, 17 bought; 241 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 821 | -20% | -25% | 28% | -20% | -20% |
| 6 hours | 567 | -36% | -44% | 26% | -83% | -35% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 359 | -17% | -21% | 25% |
| 1 hour | Not trending | 462 | -22% | -32% | 29% |
| 1 hour | Graduated | 685 | -9% | -19% | 30% |
| 1 hour | Still bonding | 136 | -73% | -100% | 15% |
| 6 hours | Trending | 249 | -35% | -42% | 26% |
| 6 hours | Not trending | 318 | -36% | -46% | 27% |
| 6 hours | Graduated | 483 | -28% | -33% | 29% |
| 6 hours | Still bonding | 84 | -82% | -100% | 10% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 367 | -3% | -20% | 29% |
| 1 hour | Not copycat | 454 | -33% | -31% | 26% |
| 6 hours | Copycat | 238 | -36% | -49% | 22% |
| 6 hours | Not copycat | 329 | -36% | -41% | 30% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: top traders already selling | 272 | -24% | -41% | -50% | -71% | - | - |
| skip: only … top traders still holding | 258 | -28% | -58% | -52% | -72% | - | - |
| skip: under … FOMO traders | 241 | -18% | -40% | +10927% | -73% | - | - |
| skip: coin is … min old | 174 | -7% | -10% | -16% | -20% | - | - |
| skip: market cap $… outside range | 119 | -5% | -1% | +3% | +4% | - | - |
| skip: liquidity only $… | 42 | -67% | -100% | -85% | -100% | - | - |
| skip: top traders only bought $… | 25 | -5% | -0% | -2% | +10% | - | - |
| skip: no DEX Screener price yet | 20 | - | - | - | - | - | - |
| skip: already holding it | 3 | +41% | +59% | -88% | -88% | - | - |
| skip: bought it recently | 3 | -18% | -18% | - | - | - | - |
| skip: already up …% since the alert | 1 | +435% | +435% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
