# Paper-trading scoreboard

Updated 2026-12-04 08:00 UTC. Fake money only.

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

**Alert scorecard** (1115 FOMO alerts logged, 23 bought; 317 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1013 | -18% | -26% | 27% | +12% | -19% |
| 6 hours | 821 | -40% | -49% | 22% | -67% | -39% |
| 24 hours | 129 | -36% | -46% | 16% | -95% | -36% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 428 | -14% | -21% | 26% |
| 1 hour | Not trending | 585 | -21% | -32% | 28% |
| 1 hour | Graduated | 837 | -9% | -19% | 30% |
| 1 hour | Still bonding | 176 | -63% | -100% | 16% |
| 6 hours | Trending | 359 | -39% | -48% | 21% |
| 6 hours | Not trending | 462 | -40% | -51% | 23% |
| 6 hours | Graduated | 685 | -32% | -40% | 25% |
| 6 hours | Still bonding | 136 | -80% | -100% | 7% |
| 24 hours | Trending | 66 | -42% | -56% | 14% |
| 24 hours | Not trending | 63 | -31% | -41% | 19% |
| 24 hours | Graduated | 122 | -33% | -42% | 17% |
| 24 hours | Still bonding | 7 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 431 | -5% | -18% | 29% |
| 1 hour | Not copycat | 582 | -28% | -36% | 26% |
| 6 hours | Copycat | 367 | -39% | -51% | 18% |
| 6 hours | Not copycat | 454 | -40% | -47% | 26% |
| 24 hours | Copycat | 46 | -53% | -67% | 11% |
| 24 hours | Not copycat | 83 | -27% | -40% | 19% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 324 | -32% | -65% | -54% | -77% | -8% | -37% |
| skip: under … FOMO traders | 317 | -24% | -40% | +7526% | -69% | -38% | -58% |
| skip: top traders already selling | 311 | -24% | -35% | -50% | -66% | -63% | -70% |
| skip: coin is … min old | 200 | -7% | -14% | -23% | -31% | -38% | -50% |
| skip: market cap $… outside range | 134 | -5% | -1% | -0% | +2% | -4% | -3% |
| skip: liquidity only $… | 48 | -58% | -100% | -79% | -100% | -92% | -100% |
| skip: top traders only bought $… | 34 | -5% | +1% | -7% | +1% | - | - |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | +143% | +184% | -38% | -32% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -45% | -45% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
