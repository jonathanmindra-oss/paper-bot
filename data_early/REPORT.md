# Paper-trading scoreboard

Updated 2026-12-04 11:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $108.01 (+8.0%) = cash $103.23 + open coins $4.78 (started $100.00)
- Closed trades: 23 | wins 8 | open 1
- Profit: +$9.82 | average win +$8.13 | average loss -$3.68
- Profit without the single best trade: -$2.82
- How trades ended: stop loss 15, take profit 8

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Speter | 12-04 09:25 | $6.59 | -27% |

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

**Alert scorecard** (1165 FOMO alerts logged, 24 bought; 336 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1067 | -19% | -26% | 27% | +13% | -20% |
| 6 hours | 941 | -40% | -51% | 22% | -70% | -39% |
| 24 hours | 200 | -32% | -44% | 18% | -95% | -32% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 444 | -15% | -21% | 25% |
| 1 hour | Not trending | 623 | -22% | -32% | 28% |
| 1 hour | Graduated | 885 | -10% | -19% | 29% |
| 1 hour | Still bonding | 182 | -64% | -100% | 15% |
| 6 hours | Trending | 405 | -42% | -51% | 20% |
| 6 hours | Not trending | 536 | -39% | -52% | 24% |
| 6 hours | Graduated | 778 | -32% | -42% | 26% |
| 6 hours | Still bonding | 163 | -76% | -100% | 7% |
| 24 hours | Trending | 99 | -26% | -43% | 17% |
| 24 hours | Not trending | 101 | -37% | -45% | 19% |
| 24 hours | Graduated | 180 | -26% | -39% | 19% |
| 24 hours | Still bonding | 20 | -87% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 468 | -7% | -18% | 29% |
| 1 hour | Not copycat | 599 | -28% | -36% | 26% |
| 6 hours | Copycat | 411 | -37% | -49% | 20% |
| 6 hours | Not copycat | 530 | -42% | -55% | 24% |
| 24 hours | Copycat | 66 | -53% | -69% | 11% |
| 24 hours | Not copycat | 134 | -22% | -35% | 22% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 336 | -23% | -39% | +5913% | -67% | -57% | -77% |
| skip: only … top traders still holding | 334 | -33% | -65% | -54% | -77% | -26% | -48% |
| skip: top traders already selling | 321 | -25% | -37% | -50% | -67% | -63% | -70% |
| skip: coin is … min old | 206 | -7% | -14% | -25% | -31% | -16% | -55% |
| skip: market cap $… outside range | 150 | -5% | -1% | -0% | +2% | -6% | -6% |
| skip: liquidity only $… | 49 | -59% | -100% | -81% | -100% | -84% | -100% |
| skip: top traders only bought $… | 35 | -8% | -2% | -2% | +2% | -27% | -27% |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | +143% | +184% | -60% | -72% | - | - |
| skip: big-name copycat (…) | 5 | - | - | - | - | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | - | - |

## Coinbase trend rules

- Not started yet.
