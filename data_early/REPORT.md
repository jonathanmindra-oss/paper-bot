# Paper-trading scoreboard

Updated 2026-12-04 10:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $111.25 (+11.2%) = cash $103.23 + open coins $8.02 (started $100.00)
- Closed trades: 23 | wins 8 | open 1
- Profit: +$9.82 | average win +$8.13 | average loss -$3.68
- Profit without the single best trade: -$2.82
- How trades ended: stop loss 15, take profit 8

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Speter | 12-04 09:25 | $6.59 | +22% |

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

**Alert scorecard** (1149 FOMO alerts logged, 24 bought; 331 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1060 | -19% | -26% | 27% | +13% | -20% |
| 6 hours | 918 | -40% | -51% | 22% | -70% | -39% |
| 24 hours | 184 | -36% | -45% | 16% | -95% | -35% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 443 | -15% | -21% | 25% |
| 1 hour | Not trending | 617 | -22% | -32% | 28% |
| 1 hour | Graduated | 879 | -10% | -19% | 29% |
| 1 hour | Still bonding | 181 | -64% | -100% | 15% |
| 6 hours | Trending | 395 | -41% | -49% | 20% |
| 6 hours | Not trending | 523 | -39% | -51% | 24% |
| 6 hours | Graduated | 760 | -32% | -42% | 26% |
| 6 hours | Still bonding | 158 | -75% | -100% | 7% |
| 24 hours | Trending | 91 | -35% | -53% | 14% |
| 24 hours | Not trending | 93 | -37% | -45% | 17% |
| 24 hours | Graduated | 167 | -31% | -40% | 17% |
| 24 hours | Still bonding | 17 | -85% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 466 | -7% | -18% | 29% |
| 1 hour | Not copycat | 594 | -28% | -37% | 25% |
| 6 hours | Copycat | 400 | -36% | -49% | 20% |
| 6 hours | Not copycat | 518 | -42% | -54% | 24% |
| 24 hours | Copycat | 64 | -54% | -71% | 11% |
| 24 hours | Not copycat | 120 | -26% | -37% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 331 | -23% | -39% | +6215% | -67% | -56% | -77% |
| skip: only … top traders still holding | 328 | -33% | -65% | -53% | -75% | -24% | -45% |
| skip: top traders already selling | 320 | -25% | -37% | -50% | -67% | -61% | -67% |
| skip: coin is … min old | 206 | -7% | -14% | -24% | -31% | -30% | -57% |
| skip: market cap $… outside range | 147 | -5% | -2% | -0% | +2% | -5% | -6% |
| skip: liquidity only $… | 48 | -59% | -100% | -81% | -100% | -84% | -100% |
| skip: top traders only bought $… | 35 | -5% | -2% | -2% | +4% | -27% | -27% |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | +143% | +184% | -58% | -79% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | - | - |

## Coinbase trend rules

- Not started yet.
