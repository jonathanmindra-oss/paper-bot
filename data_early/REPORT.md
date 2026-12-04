# Paper-trading scoreboard

Updated 2026-12-04 04:55 UTC. Fake money only.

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

**Alert scorecard** (1016 FOMO alerts logged, 21 bought; 286 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 891 | -18% | -24% | 28% | -11% | -19% |
| 6 hours | 669 | -38% | -47% | 24% | -65% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 387 | -15% | -20% | 26% |
| 1 hour | Not trending | 504 | -21% | -30% | 29% |
| 1 hour | Graduated | 741 | -10% | -19% | 30% |
| 1 hour | Still bonding | 150 | -61% | -100% | 18% |
| 6 hours | Trending | 296 | -37% | -45% | 23% |
| 6 hours | Not trending | 373 | -38% | -47% | 25% |
| 6 hours | Graduated | 564 | -30% | -34% | 27% |
| 6 hours | Still bonding | 105 | -81% | -100% | 8% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 396 | -4% | -18% | 30% |
| 1 hour | Not copycat | 495 | -30% | -31% | 26% |
| 6 hours | Copycat | 286 | -37% | -49% | 21% |
| 6 hours | Not copycat | 383 | -38% | -44% | 26% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 286 | -24% | -57% | -53% | -75% | - | - |
| skip: under … FOMO traders | 286 | -20% | -38% | +8669% | -69% | - | - |
| skip: top traders already selling | 285 | -22% | -36% | -52% | -71% | - | - |
| skip: coin is … min old | 191 | -8% | -14% | -20% | -23% | - | - |
| skip: market cap $… outside range | 127 | -5% | -1% | +1% | +3% | - | - |
| skip: liquidity only $… | 45 | -68% | -100% | -77% | -100% | - | - |
| skip: top traders only bought $… | 28 | -3% | +1% | -7% | +4% | - | - |
| skip: no DEX Screener price yet | 22 | - | - | - | - | - | - |
| skip: already holding it | 6 | +21% | +11% | -38% | -32% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -45% | -45% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
