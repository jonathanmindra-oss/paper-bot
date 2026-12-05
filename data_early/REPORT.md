# Paper-trading scoreboard

Updated 2026-12-05 19:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $69.70 (-30.3%) = cash $69.70 + open coins $0.00 (started $100.00)
- Closed trades: 52 | wins 13 | open 0
- Profit: -$30.30 | average win +$7.34 | average loss -$3.22
- Profit without the single best trade: -$42.94
- How trades ended: stop loss 39, take profit 13

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 02:40 | 56A4As1E | -$3.07 | stop loss (-64%) |
| 12-05 04:15 | safecoin | +$4.68 | take profit (+107%) |
| 12-05 03:55 | DOOMO | -$2.73 | stop loss (-59%) |
| 12-05 03:30 | i=nu | -$2.06 | stop loss (-44%) |
| 12-05 07:40 | P=U55Y | -$2.25 | stop loss (-49%) |
| 12-05 09:50 | FREEZE | -$2.49 | stop loss (-56%) |
| 12-05 11:05 | Freeze | -$2.01 | stop loss (-46%) |
| 12-05 18:35 | Quanticular | -$1.86 | stop loss (-44%) |
| 12-05 18:45 | LAURA | -$2.17 | stop loss (-53%) |
| 12-05 19:00 | pode | +$4.94 | take profit (+132%) |

**Alert scorecard** (2418 FOMO alerts logged, 52 bought; 729 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2208 | -12% | -26% | 27% | +67% | -14% |
| 6 hours | 2064 | -35% | -50% | 20% | -19% | -35% |
| 24 hours | 1375 | -38% | -72% | 13% | +31% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 849 | -13% | -21% | 28% |
| 1 hour | Not trending | 1359 | -12% | -32% | 26% |
| 1 hour | Graduated | 1769 | -7% | -15% | 31% |
| 1 hour | Still bonding | 439 | -34% | -100% | 10% |
| 6 hours | Trending | 802 | -35% | -44% | 18% |
| 6 hours | Not trending | 1262 | -35% | -56% | 22% |
| 6 hours | Graduated | 1659 | -28% | -36% | 24% |
| 6 hours | Still bonding | 405 | -63% | -100% | 6% |
| 24 hours | Trending | 566 | -25% | -68% | 13% |
| 24 hours | Not trending | 809 | -47% | -78% | 12% |
| 24 hours | Graduated | 1105 | -28% | -62% | 14% |
| 24 hours | Still bonding | 270 | -81% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 987 | -10% | -16% | 31% |
| 1 hour | Not copycat | 1221 | -14% | -40% | 23% |
| 6 hours | Copycat | 950 | -30% | -36% | 24% |
| 6 hours | Not copycat | 1114 | -39% | -64% | 17% |
| 24 hours | Copycat | 603 | -25% | -67% | 11% |
| 24 hours | Not copycat | 772 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 749 | -40% | -66% | -56% | -79% | -41% | -87% |
| skip: under … FOMO traders | 729 | -13% | -29% | +2539% | -63% | -63% | -86% |
| skip: top traders already selling | 608 | -20% | -37% | -46% | -62% | -66% | -85% |
| skip: coin is … min old | 450 | -4% | -7% | -12% | -19% | -11% | -54% |
| skip: market cap $… outside range | 276 | -5% | -2% | -5% | -4% | -22% | -15% |
| skip: liquidity only $… | 114 | +99% | -100% | -25% | -100% | -75% | -95% |
| skip: top traders only bought $… | 85 | -16% | -4% | -18% | -9% | -32% | -30% |
| skip: no DEX Screener price yet | 44 | - | - | - | - | - | - |
| skip: already holding it | 23 | +53% | -39% | -40% | -82% | +54% | -94% |
| skip: bought it recently | 7 | -34% | -24% | -66% | -66% | -95% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 4 | +58% | -58% | -79% | -79% | -93% | -93% |

## Coinbase trend rules

- Not started yet.
