# Paper-trading scoreboard

Updated 2026-12-05 18:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $68.06 (-31.9%) = cash $62.91 + open coins $5.15 (started $100.00)
- Closed trades: 50 | wins 12 | open 1
- Profit: -$33.07 | average win +$7.54 | average loss -$3.25
- Profit without the single best trade: -$45.71
- How trades ended: stop loss 38, take profit 12

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| LAURA | 12-05 18:35 | $4.02 | +29% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 00:55 | RETARDMAXXING | -$2.37 | stop loss (-51%) |
| 12-05 00:45 | 8qaUqpEv | +$4.61 | take profit (+105%) |
| 12-05 02:40 | 56A4As1E | -$3.07 | stop loss (-64%) |
| 12-05 04:15 | safecoin | +$4.68 | take profit (+107%) |
| 12-05 03:55 | DOOMO | -$2.73 | stop loss (-59%) |
| 12-05 03:30 | i=nu | -$2.06 | stop loss (-44%) |
| 12-05 07:40 | P=U55Y | -$2.25 | stop loss (-49%) |
| 12-05 09:50 | FREEZE | -$2.49 | stop loss (-56%) |
| 12-05 11:05 | Freeze | -$2.01 | stop loss (-46%) |
| 12-05 18:35 | Quanticular | -$1.86 | stop loss (-44%) |

**Alert scorecard** (2399 FOMO alerts logged, 51 bought; 724 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2185 | -12% | -26% | 27% | +70% | -14% |
| 6 hours | 2054 | -35% | -50% | 20% | -19% | -35% |
| 24 hours | 1356 | -38% | -72% | 13% | +31% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 837 | -14% | -21% | 27% |
| 1 hour | Not trending | 1348 | -11% | -32% | 26% |
| 1 hour | Graduated | 1749 | -7% | -15% | 31% |
| 1 hour | Still bonding | 436 | -33% | -100% | 10% |
| 6 hours | Trending | 799 | -35% | -43% | 19% |
| 6 hours | Not trending | 1255 | -35% | -56% | 22% |
| 6 hours | Graduated | 1653 | -28% | -36% | 24% |
| 6 hours | Still bonding | 401 | -63% | -100% | 6% |
| 24 hours | Trending | 560 | -25% | -67% | 14% |
| 24 hours | Not trending | 796 | -47% | -78% | 12% |
| 24 hours | Graduated | 1089 | -27% | -61% | 14% |
| 24 hours | Still bonding | 267 | -82% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 980 | -11% | -16% | 31% |
| 1 hour | Not copycat | 1205 | -14% | -40% | 23% |
| 6 hours | Copycat | 947 | -30% | -36% | 24% |
| 6 hours | Not copycat | 1107 | -39% | -64% | 17% |
| 24 hours | Copycat | 595 | -24% | -67% | 11% |
| 24 hours | Not copycat | 761 | -49% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 746 | -40% | -66% | -56% | -79% | -40% | -87% |
| skip: under … FOMO traders | 724 | -13% | -29% | +2562% | -62% | -62% | -85% |
| skip: top traders already selling | 604 | -21% | -38% | -46% | -62% | -66% | -86% |
| skip: coin is … min old | 446 | -4% | -6% | -12% | -19% | -12% | -54% |
| skip: market cap $… outside range | 276 | -5% | -2% | -5% | -4% | -22% | -15% |
| skip: liquidity only $… | 111 | +99% | -100% | -25% | -100% | -74% | -95% |
| skip: top traders only bought $… | 84 | -16% | -4% | -18% | -9% | -34% | -32% |
| skip: no DEX Screener price yet | 44 | - | - | - | - | - | - |
| skip: already holding it | 23 | +53% | -39% | -40% | -82% | +54% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 4 | +58% | -58% | -79% | -79% | -93% | -93% |
| skip: bought it recently | 4 | -34% | -24% | -66% | -66% | -95% | -94% |

## Coinbase trend rules

- Not started yet.
