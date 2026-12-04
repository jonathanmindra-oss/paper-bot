# Paper-trading scoreboard

Updated 2026-12-04 04:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $101.52 (+1.5%) = cash $89.73 + open coins $11.79 (started $100.00)
- Closed trades: 19 | wins 6 | open 2
- Profit: +$1.97 | average win +$8.59 | average loss -$3.81
- Profit without the single best trade: -$10.67
- How trades ended: stop loss 13, take profit 6

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BOB | 12-04 04:10 | $6.12 | -5% |
| VAEL | 12-04 04:30 | $6.12 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 19:40 | QOGE | -$4.22 | stop loss (-73%) |
| 12-03 20:45 | ClownFlare | -$4.67 | stop loss (-85%) |
| 12-03 20:55 | 8GG8S9iV | -$5.29 | stop loss (-96%) |
| 12-03 21:35 | BTC | -$3.90 | stop loss (-75%) |
| 12-03 21:35 | OPCAT | +$12.64 | take profit (+266%) |
| 12-03 22:20 | OPCAT | +$7.08 | take profit (+135%) |
| 12-04 00:40 | 4V8HWs74 | -$4.37 | stop loss (-74%) |
| 12-04 02:20 | MINECRAFT2 | +$5.74 | take profit (+107%) |
| 12-04 03:35 | MOOSUZY | +$6.04 | take profit (+106%) |
| 12-04 03:55 | Totem | -$2.69 | stop loss (-42%) |

**Alert scorecard** (995 FOMO alerts logged, 21 bought; 277 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 876 | -18% | -24% | 28% | -9% | -18% |
| 6 hours | 655 | -38% | -47% | 24% | -65% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 380 | -15% | -20% | 27% |
| 1 hour | Not trending | 496 | -21% | -30% | 29% |
| 1 hour | Graduated | 729 | -9% | -18% | 30% |
| 1 hour | Still bonding | 147 | -62% | -100% | 18% |
| 6 hours | Trending | 289 | -37% | -46% | 24% |
| 6 hours | Not trending | 366 | -38% | -47% | 25% |
| 6 hours | Graduated | 553 | -30% | -36% | 27% |
| 6 hours | Still bonding | 102 | -81% | -100% | 8% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 392 | -4% | -18% | 30% |
| 1 hour | Not copycat | 484 | -30% | -30% | 27% |
| 6 hours | Copycat | 276 | -37% | -49% | 21% |
| 6 hours | Not copycat | 379 | -38% | -44% | 27% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: top traders already selling | 282 | -22% | -35% | -53% | -73% | - | - |
| skip: only … top traders still holding | 279 | -24% | -57% | -53% | -76% | - | - |
| skip: under … FOMO traders | 277 | -20% | -38% | +9127% | -73% | - | - |
| skip: coin is … min old | 186 | -8% | -12% | -19% | -22% | - | - |
| skip: market cap $… outside range | 124 | -5% | -1% | +1% | +4% | - | - |
| skip: liquidity only $… | 45 | -67% | -100% | -76% | -95% | - | - |
| skip: top traders only bought $… | 27 | -3% | +1% | -7% | +4% | - | - |
| skip: no DEX Screener price yet | 21 | - | - | - | - | - | - |
| skip: already holding it | 5 | +21% | +11% | -38% | -32% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -45% | -45% | - | - |
| skip: already up …% since the alert | 2 | +435% | +435% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
