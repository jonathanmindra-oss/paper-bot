# Paper-trading scoreboard

Updated 2026-12-04 05:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $96.29 (-3.7%) = cash $96.29 + open coins $0.00 (started $100.00)
- Closed trades: 21 | wins 6 | open 0
- Profit: -$3.71 | average win +$8.59 | average loss -$3.68
- Profit without the single best trade: -$16.35
- How trades ended: stop loss 15, take profit 6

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

**Alert scorecard** (1026 FOMO alerts logged, 21 bought; 293 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 902 | -19% | -25% | 28% | -13% | -19% |
| 6 hours | 682 | -38% | -47% | 24% | -65% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 392 | -16% | -21% | 26% |
| 1 hour | Not trending | 510 | -22% | -31% | 29% |
| 1 hour | Graduated | 749 | -10% | -19% | 30% |
| 1 hour | Still bonding | 153 | -61% | -100% | 18% |
| 6 hours | Trending | 298 | -37% | -45% | 23% |
| 6 hours | Not trending | 384 | -39% | -48% | 25% |
| 6 hours | Graduated | 571 | -30% | -33% | 27% |
| 6 hours | Still bonding | 111 | -82% | -100% | 7% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 398 | -4% | -18% | 30% |
| 1 hour | Not copycat | 504 | -31% | -33% | 26% |
| 6 hours | Copycat | 293 | -37% | -49% | 21% |
| 6 hours | Not copycat | 389 | -39% | -44% | 26% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 293 | -21% | -38% | +8372% | -68% | - | - |
| skip: only … top traders still holding | 292 | -25% | -57% | -54% | -77% | - | - |
| skip: top traders already selling | 285 | -23% | -37% | -52% | -71% | - | - |
| skip: coin is … min old | 191 | -9% | -14% | -20% | -22% | - | - |
| skip: market cap $… outside range | 127 | -5% | -1% | +1% | +3% | - | - |
| skip: liquidity only $… | 47 | -69% | -100% | -78% | -100% | - | - |
| skip: top traders only bought $… | 28 | -1% | +2% | -7% | +4% | - | - |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 6 | +21% | +11% | -38% | -32% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -45% | -45% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
