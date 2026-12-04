# Paper-trading scoreboard

Updated 2026-12-04 05:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $98.88 (-1.1%) = cash $90.51 + open coins $8.37 (started $100.00)
- Closed trades: 21 | wins 6 | open 1
- Profit: -$3.71 | average win +$8.59 | average loss -$3.68
- Profit without the single best trade: -$16.35
- How trades ended: stop loss 15, take profit 6

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BUFFETT | 12-04 05:15 | $5.78 | +46% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 20:55 | 8GG8S9iV | -$5.29 | stop loss (-96%) |
| 12-03 21:35 | BTC | -$3.90 | stop loss (-75%) |
| 12-03 21:35 | OPCAT | +$12.64 | take profit (+266%) |
| 12-03 22:20 | OPCAT | +$7.08 | take profit (+135%) |
| 12-04 00:40 | 4V8HWs74 | -$4.37 | stop loss (-74%) |
| 12-04 02:20 | MINECRAFT2 | +$5.74 | take profit (+107%) |
| 12-04 03:35 | MOOSUZY | +$6.04 | take profit (+106%) |
| 12-04 03:55 | Totem | -$2.69 | stop loss (-42%) |
| 12-04 04:50 | BOB | -$2.58 | stop loss (-41%) |
| 12-04 04:45 | VAEL | -$3.10 | stop loss (-50%) |

**Alert scorecard** (1038 FOMO alerts logged, 22 bought; 299 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 921 | -20% | -26% | 27% | -17% | -20% |
| 6 hours | 703 | -38% | -47% | 24% | -65% | -37% |
| 24 hours | 21 | -27% | -41% | 10% | - | -27% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 395 | -16% | -22% | 26% |
| 1 hour | Not trending | 526 | -23% | -32% | 29% |
| 1 hour | Graduated | 763 | -11% | -20% | 30% |
| 1 hour | Still bonding | 158 | -63% | -100% | 17% |
| 6 hours | Trending | 303 | -37% | -46% | 23% |
| 6 hours | Not trending | 400 | -39% | -48% | 24% |
| 6 hours | Graduated | 590 | -30% | -35% | 27% |
| 6 hours | Still bonding | 113 | -82% | -100% | 7% |
| 24 hours | Trending | 12 | -14% | -41% | 17% |
| 24 hours | Not trending | 9 | -45% | -41% | 0% |
| 24 hours | Graduated | 20 | -23% | -40% | 10% |
| 24 hours | Still bonding | 1 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 401 | -4% | -18% | 30% |
| 1 hour | Not copycat | 520 | -32% | -36% | 25% |
| 6 hours | Copycat | 309 | -37% | -49% | 21% |
| 6 hours | Not copycat | 394 | -39% | -45% | 26% |
| 24 hours | Copycat | 6 | -65% | -71% | 0% |
| 24 hours | Not copycat | 15 | -12% | -36% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 299 | -21% | -39% | +8172% | -71% | -32% | -71% |
| skip: only … top traders still holding | 296 | -26% | -59% | -53% | -77% | +13% | -26% |
| skip: top traders already selling | 286 | -24% | -38% | -51% | -68% | -78% | -84% |
| skip: coin is … min old | 191 | -10% | -14% | -21% | -23% | -39% | -40% |
| skip: market cap $… outside range | 127 | -5% | -1% | +1% | +3% | - | - |
| skip: liquidity only $… | 47 | -69% | -100% | -79% | -100% | - | - |
| skip: top traders only bought $… | 30 | -1% | +2% | -5% | +7% | - | - |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 10 | -11% | -39% | -38% | -32% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -45% | -45% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
