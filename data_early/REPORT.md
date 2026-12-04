# Paper-trading scoreboard

Updated 2026-12-04 06:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $105.41 (+5.4%) = cash $97.01 + open coins $8.40 (started $100.00)
- Closed trades: 22 | wins 7 | open 1
- Profit: +$3.20 | average win +$8.35 | average loss -$3.68
- Profit without the single best trade: -$9.44
- How trades ended: stop loss 15, take profit 7

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Jesus | 12-04 05:55 | $6.19 | +36% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 21:35 | BTC | -$3.90 | stop loss (-75%) |
| 12-03 21:35 | OPCAT | +$12.64 | take profit (+266%) |
| 12-03 22:20 | OPCAT | +$7.08 | take profit (+135%) |
| 12-04 00:40 | 4V8HWs74 | -$4.37 | stop loss (-74%) |
| 12-04 02:20 | MINECRAFT2 | +$5.74 | take profit (+107%) |
| 12-04 03:35 | MOOSUZY | +$6.04 | take profit (+106%) |
| 12-04 03:55 | Totem | -$2.69 | stop loss (-42%) |
| 12-04 04:50 | BOB | -$2.58 | stop loss (-41%) |
| 12-04 04:45 | VAEL | -$3.10 | stop loss (-50%) |
| 12-04 05:45 | BUFFETT | +$6.91 | take profit (+124%) |

**Alert scorecard** (1060 FOMO alerts logged, 23 bought; 307 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 938 | -20% | -25% | 27% | -17% | -20% |
| 6 hours | 732 | -39% | -48% | 23% | -65% | -38% |
| 24 hours | 48 | -30% | -40% | 12% | - | -30% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 403 | -17% | -22% | 25% |
| 1 hour | Not trending | 535 | -23% | -31% | 29% |
| 1 hour | Graduated | 776 | -11% | -20% | 30% |
| 1 hour | Still bonding | 162 | -63% | -100% | 17% |
| 6 hours | Trending | 312 | -38% | -46% | 22% |
| 6 hours | Not trending | 420 | -40% | -49% | 24% |
| 6 hours | Graduated | 615 | -31% | -37% | 26% |
| 6 hours | Still bonding | 117 | -81% | -100% | 7% |
| 24 hours | Trending | 28 | -25% | -40% | 14% |
| 24 hours | Not trending | 20 | -37% | -35% | 10% |
| 24 hours | Graduated | 46 | -27% | -38% | 13% |
| 24 hours | Still bonding | 2 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 410 | -4% | -18% | 30% |
| 1 hour | Not copycat | 528 | -33% | -35% | 25% |
| 6 hours | Copycat | 330 | -38% | -49% | 19% |
| 6 hours | Not copycat | 402 | -39% | -46% | 26% |
| 24 hours | Copycat | 11 | -61% | -60% | 0% |
| 24 hours | Not copycat | 37 | -21% | -35% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 307 | -23% | -40% | +8094% | -72% | -32% | -71% |
| skip: only … top traders still holding | 298 | -28% | -64% | -54% | -76% | -1% | -25% |
| skip: top traders already selling | 297 | -24% | -38% | -52% | -68% | -54% | -51% |
| skip: coin is … min old | 195 | -10% | -14% | -21% | -27% | -28% | -36% |
| skip: market cap $… outside range | 128 | -5% | -1% | +1% | +3% | -9% | +2% |
| skip: liquidity only $… | 47 | -69% | -100% | -78% | -100% | -100% | -100% |
| skip: top traders only bought $… | 31 | -2% | +1% | -5% | +7% | - | - |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | -11% | -39% | -38% | -32% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -45% | -45% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
