# Paper-trading scoreboard

Updated 2026-12-04 12:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $115.58 (+15.6%) = cash $90.05 + open coins $25.53 (started $100.00)
- Closed trades: 23 | wins 8 | open 3
- Profit: +$9.82 | average win +$8.13 | average loss -$3.68
- Profit without the single best trade: -$2.82
- How trades ended: stop loss 15, take profit 8

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Speter | 12-04 09:25 | $6.59 | +5% |
| Lucy | 12-04 11:15 | $6.59 | +86% |
| Doomo | 12-04 12:30 | $6.59 | -1% |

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

**Alert scorecard** (1197 FOMO alerts logged, 26 bought; 338 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1094 | -19% | -26% | 27% | +16% | -20% |
| 6 hours | 989 | -39% | -54% | 22% | -29% | -39% |
| 24 hours | 233 | -37% | -53% | 17% | -92% | -36% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 458 | -15% | -21% | 26% |
| 1 hour | Not trending | 636 | -23% | -32% | 28% |
| 1 hour | Graduated | 906 | -10% | -19% | 29% |
| 1 hour | Still bonding | 188 | -65% | -100% | 15% |
| 6 hours | Trending | 417 | -35% | -50% | 20% |
| 6 hours | Not trending | 572 | -41% | -56% | 23% |
| 6 hours | Graduated | 815 | -31% | -43% | 26% |
| 6 hours | Still bonding | 174 | -77% | -100% | 6% |
| 24 hours | Trending | 114 | -33% | -56% | 16% |
| 24 hours | Not trending | 119 | -41% | -46% | 18% |
| 24 hours | Graduated | 205 | -30% | -40% | 19% |
| 24 hours | Still bonding | 28 | -90% | -100% | 4% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 488 | -9% | -18% | 28% |
| 1 hour | Not copycat | 606 | -28% | -36% | 26% |
| 6 hours | Copycat | 421 | -37% | -49% | 21% |
| 6 hours | Not copycat | 568 | -40% | -59% | 23% |
| 24 hours | Copycat | 87 | -56% | -71% | 8% |
| 24 hours | Not copycat | 146 | -26% | -40% | 22% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 351 | -33% | -66% | -56% | -78% | -35% | -59% |
| skip: under … FOMO traders | 338 | -24% | -39% | +5530% | -64% | -60% | -82% |
| skip: top traders already selling | 326 | -26% | -38% | -49% | -67% | -65% | -74% |
| skip: coin is … min old | 206 | -7% | -14% | -23% | -31% | -21% | -59% |
| skip: market cap $… outside range | 156 | -5% | -2% | -0% | +2% | -9% | -6% |
| skip: liquidity only $… | 50 | -60% | -100% | -81% | -100% | -85% | -96% |
| skip: top traders only bought $… | 36 | -8% | -2% | -4% | +4% | -18% | +1% |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | +143% | +184% | -8% | -92% | - | - |
| skip: big-name copycat (…) | 5 | -65% | -67% | - | - | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | - | - |

## Coinbase trend rules

- Not started yet.
