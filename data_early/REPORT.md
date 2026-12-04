# Paper-trading scoreboard

Updated 2026-12-04 08:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $109.82 (+9.8%) = cash $109.82 + open coins $0.00 (started $100.00)
- Closed trades: 23 | wins 8 | open 0
- Profit: +$9.82 | average win +$8.13 | average loss -$3.68
- Profit without the single best trade: -$2.82
- How trades ended: stop loss 15, take profit 8

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 21:35 | OPCAT | +$12.64 | take profit (+266%) |
| 12-03 22:20 | OPCAT | +$7.08 | take profit (+135%) |
| 12-04 00:40 | 4V8HWs74 | -$4.37 | stop loss (-74%) |
| 12-04 02:20 | MINECRAFT2 | +$5.74 | take profit (+107%) |
| 12-04 03:35 | MOOSUZY | +$6.04 | take profit (+106%) |
| 12-04 03:55 | Totem | -$2.69 | stop loss (-42%) |
| 12-04 04:50 | BOB | -$2.58 | stop loss (-41%) |
| 12-04 04:45 | VAEL | -$3.10 | stop loss (-50%) |
| 12-04 05:45 | BUFFETT | +$6.91 | take profit (+124%) |
| 12-04 06:15 | Jesus | +$6.62 | take profit (+111%) |

**Alert scorecard** (1126 FOMO alerts logged, 23 bought; 319 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1032 | -19% | -26% | 27% | +12% | -19% |
| 6 hours | 857 | -39% | -49% | 23% | -67% | -39% |
| 24 hours | 156 | -37% | -50% | 16% | -95% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 434 | -14% | -21% | 25% |
| 1 hour | Not trending | 598 | -22% | -33% | 28% |
| 1 hour | Graduated | 854 | -9% | -19% | 29% |
| 1 hour | Still bonding | 178 | -63% | -100% | 16% |
| 6 hours | Trending | 369 | -39% | -48% | 21% |
| 6 hours | Not trending | 488 | -39% | -51% | 24% |
| 6 hours | Graduated | 717 | -31% | -39% | 26% |
| 6 hours | Still bonding | 140 | -80% | -100% | 6% |
| 24 hours | Trending | 79 | -40% | -56% | 14% |
| 24 hours | Not trending | 77 | -35% | -45% | 18% |
| 24 hours | Graduated | 146 | -33% | -44% | 17% |
| 24 hours | Still bonding | 10 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 444 | -6% | -18% | 29% |
| 1 hour | Not copycat | 588 | -28% | -36% | 25% |
| 6 hours | Copycat | 386 | -38% | -50% | 19% |
| 6 hours | Not copycat | 471 | -40% | -48% | 26% |
| 24 hours | Copycat | 55 | -54% | -71% | 13% |
| 24 hours | Not copycat | 101 | -28% | -41% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 324 | -32% | -65% | -55% | -77% | -17% | -41% |
| skip: under … FOMO traders | 319 | -24% | -41% | +7240% | -68% | -47% | -63% |
| skip: top traders already selling | 317 | -25% | -36% | -49% | -66% | -62% | -70% |
| skip: coin is … min old | 202 | -7% | -14% | -24% | -30% | -37% | -55% |
| skip: market cap $… outside range | 137 | -6% | -2% | +0% | +2% | -4% | -3% |
| skip: liquidity only $… | 48 | -59% | -100% | -79% | -100% | -94% | -100% |
| skip: top traders only bought $… | 34 | -5% | -2% | -6% | +2% | -73% | -73% |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | +143% | +184% | -38% | -32% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
