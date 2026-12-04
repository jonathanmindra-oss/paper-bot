# Paper-trading scoreboard

Updated 2026-12-04 06:35 UTC. Fake money only.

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

**Alert scorecard** (1074 FOMO alerts logged, 23 bought; 311 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 958 | -19% | -25% | 28% | -5% | -19% |
| 6 hours | 761 | -38% | -48% | 23% | -67% | -38% |
| 24 hours | 69 | -24% | -36% | 16% | - | -24% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 408 | -18% | -22% | 25% |
| 1 hour | Not trending | 550 | -20% | -30% | 29% |
| 1 hour | Graduated | 789 | -10% | -19% | 30% |
| 1 hour | Still bonding | 169 | -61% | -100% | 17% |
| 6 hours | Trending | 322 | -39% | -47% | 22% |
| 6 hours | Not trending | 439 | -38% | -49% | 24% |
| 6 hours | Graduated | 634 | -30% | -37% | 26% |
| 6 hours | Still bonding | 127 | -78% | -100% | 7% |
| 24 hours | Trending | 37 | -28% | -40% | 11% |
| 24 hours | Not trending | 32 | -20% | -34% | 22% |
| 24 hours | Graduated | 65 | -20% | -33% | 17% |
| 24 hours | Still bonding | 4 | -100% | -100% | 0% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 415 | -5% | -18% | 30% |
| 1 hour | Not copycat | 543 | -29% | -35% | 26% |
| 6 hours | Copycat | 341 | -38% | -50% | 19% |
| 6 hours | Not copycat | 420 | -39% | -46% | 26% |
| 24 hours | Copycat | 18 | -50% | -46% | 6% |
| 24 hours | Not copycat | 51 | -15% | -32% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 311 | -24% | -41% | +7836% | -72% | -46% | -84% |
| skip: only … top traders still holding | 308 | -28% | -64% | -54% | -77% | +11% | -26% |
| skip: top traders already selling | 301 | -24% | -38% | -49% | -67% | -51% | -45% |
| skip: coin is … min old | 195 | -10% | -14% | -22% | -27% | -22% | -30% |
| skip: market cap $… outside range | 128 | -5% | -1% | +0% | +2% | -11% | -13% |
| skip: liquidity only $… | 47 | -58% | -100% | -78% | -100% | -87% | -100% |
| skip: top traders only bought $… | 31 | -5% | -0% | -5% | +7% | - | - |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | +107% | +81% | -38% | -32% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -45% | -45% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -95% | -95% | - | - |

## Coinbase trend rules

- Not started yet.
