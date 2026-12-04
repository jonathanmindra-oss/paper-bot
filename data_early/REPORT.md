# Paper-trading scoreboard

Updated 2026-12-04 13:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $109.61 (+9.6%) = cash $92.43 + open coins $17.18 (started $100.00)
- Closed trades: 26 | wins 9 | open 3
- Profit: +$12.97 | average win +$8.29 | average loss -$3.63
- Profit without the single best trade: +$0.33
- How trades ended: stop loss 17, take profit 9

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | -19% |
| Blindbench | 12-04 13:35 | $6.78 | -39% |
| AEQUOR | 12-04 13:40 | $6.78 | +10% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 02:20 | MINECRAFT2 | +$5.74 | take profit (+107%) |
| 12-04 03:35 | MOOSUZY | +$6.04 | take profit (+106%) |
| 12-04 03:55 | Totem | -$2.69 | stop loss (-42%) |
| 12-04 04:50 | BOB | -$2.58 | stop loss (-41%) |
| 12-04 04:45 | VAEL | -$3.10 | stop loss (-50%) |
| 12-04 05:45 | BUFFETT | +$6.91 | take profit (+124%) |
| 12-04 06:15 | Jesus | +$6.62 | take profit (+111%) |
| 12-04 12:35 | Speter | +$9.57 | take profit (+150%) |
| 12-04 12:55 | Lucy | -$3.35 | stop loss (-50%) |
| 12-04 12:40 | Doomo | -$3.07 | stop loss (-46%) |

**Alert scorecard** (1234 FOMO alerts logged, 29 bought; 351 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1124 | -20% | -26% | 27% | +11% | -21% |
| 6 hours | 1032 | -39% | -54% | 22% | -29% | -39% |
| 24 hours | 278 | -39% | -54% | 17% | -65% | -38% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 470 | -16% | -22% | 26% |
| 1 hour | Not trending | 654 | -24% | -33% | 28% |
| 1 hour | Graduated | 926 | -10% | -19% | 29% |
| 1 hour | Still bonding | 198 | -67% | -100% | 14% |
| 6 hours | Trending | 434 | -34% | -48% | 22% |
| 6 hours | Not trending | 598 | -43% | -58% | 23% |
| 6 hours | Graduated | 854 | -31% | -43% | 26% |
| 6 hours | Still bonding | 178 | -78% | -100% | 6% |
| 24 hours | Trending | 128 | -33% | -54% | 16% |
| 24 hours | Not trending | 150 | -44% | -53% | 18% |
| 24 hours | Graduated | 243 | -31% | -40% | 19% |
| 24 hours | Still bonding | 35 | -92% | -100% | 3% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 499 | -9% | -18% | 28% |
| 1 hour | Not copycat | 625 | -29% | -39% | 25% |
| 6 hours | Copycat | 444 | -36% | -47% | 21% |
| 6 hours | Not copycat | 588 | -41% | -61% | 23% |
| 24 hours | Copycat | 109 | -54% | -71% | 7% |
| 24 hours | Not copycat | 169 | -29% | -43% | 23% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 360 | -35% | -68% | -57% | -79% | -41% | -77% |
| skip: under … FOMO traders | 351 | -23% | -39% | +5424% | -64% | -59% | -79% |
| skip: top traders already selling | 332 | -26% | -40% | -49% | -67% | -67% | -81% |
| skip: coin is … min old | 214 | -7% | -14% | -22% | -29% | -24% | -60% |
| skip: market cap $… outside range | 163 | -5% | -2% | -1% | +2% | -12% | -7% |
| skip: liquidity only $… | 51 | -61% | -100% | -82% | -100% | -86% | -100% |
| skip: top traders only bought $… | 38 | -8% | -2% | -6% | +2% | -33% | -36% |
| skip: no DEX Screener price yet | 25 | - | - | - | - | - | - |
| skip: already holding it | 12 | +143% | +184% | -8% | -92% | - | - |
| skip: big-name copycat (…) | 5 | -65% | -67% | - | - | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | - | - |

## Coinbase trend rules

- Not started yet.
