# Paper-trading scoreboard

Updated 2026-12-04 08:20 UTC. Fake money only.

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

**Alert scorecard** (1118 FOMO alerts logged, 23 bought; 318 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1021 | -19% | -26% | 27% | +12% | -19% |
| 6 hours | 842 | -39% | -49% | 22% | -67% | -39% |
| 24 hours | 135 | -38% | -47% | 16% | -95% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 431 | -15% | -21% | 26% |
| 1 hour | Not trending | 590 | -22% | -33% | 28% |
| 1 hour | Graduated | 844 | -9% | -20% | 29% |
| 1 hour | Still bonding | 177 | -63% | -100% | 16% |
| 6 hours | Trending | 366 | -39% | -48% | 21% |
| 6 hours | Not trending | 476 | -39% | -51% | 24% |
| 6 hours | Graduated | 705 | -31% | -39% | 26% |
| 6 hours | Still bonding | 137 | -80% | -100% | 7% |
| 24 hours | Trending | 70 | -44% | -57% | 13% |
| 24 hours | Not trending | 65 | -31% | -41% | 18% |
| 24 hours | Graduated | 128 | -34% | -44% | 16% |
| 24 hours | Still bonding | 7 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 435 | -6% | -18% | 29% |
| 1 hour | Not copycat | 586 | -28% | -36% | 25% |
| 6 hours | Copycat | 379 | -39% | -50% | 18% |
| 6 hours | Not copycat | 463 | -40% | -47% | 26% |
| 24 hours | Copycat | 49 | -55% | -82% | 10% |
| 24 hours | Not copycat | 86 | -28% | -40% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 324 | -33% | -66% | -54% | -75% | -9% | -37% |
| skip: under … FOMO traders | 318 | -24% | -40% | +7526% | -69% | -38% | -41% |
| skip: top traders already selling | 311 | -24% | -36% | -50% | -66% | -63% | -66% |
| skip: coin is … min old | 201 | -7% | -14% | -23% | -30% | -42% | -55% |
| skip: market cap $… outside range | 136 | -5% | -1% | +0% | +2% | -4% | -3% |
| skip: liquidity only $… | 48 | -58% | -100% | -79% | -100% | -92% | -100% |
| skip: top traders only bought $… | 34 | -5% | -0% | -6% | +4% | - | - |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | +143% | +184% | -38% | -32% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -45% | -45% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
