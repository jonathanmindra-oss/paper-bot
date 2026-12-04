# Paper-trading scoreboard

Updated 2026-12-04 15:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $110.77 (+10.8%) = cash $93.73 + open coins $17.04 (started $100.00)
- Closed trades: 30 | wins 10 | open 2
- Profit: +$7.64 | average win +$8.12 | average loss -$3.68
- Profit without the single best trade: -$5.00
- How trades ended: stop loss 20, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | +72% |
| Huss | 12-04 14:30 | $6.93 | -26% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 04:45 | VAEL | -$3.10 | stop loss (-50%) |
| 12-04 05:45 | BUFFETT | +$6.91 | take profit (+124%) |
| 12-04 06:15 | Jesus | +$6.62 | take profit (+111%) |
| 12-04 12:35 | Speter | +$9.57 | take profit (+150%) |
| 12-04 12:55 | Lucy | -$3.35 | stop loss (-50%) |
| 12-04 12:40 | Doomo | -$3.07 | stop loss (-46%) |
| 12-04 13:55 | Blindbench | -$4.07 | stop loss (-59%) |
| 12-04 14:00 | AEQUOR | +$6.59 | take profit (+101%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |

**Alert scorecard** (1326 FOMO alerts logged, 32 bought; 373 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1160 | -20% | -26% | 27% | +9% | -21% |
| 6 hours | 1056 | -39% | -53% | 22% | -29% | -39% |
| 24 hours | 343 | -38% | -55% | 18% | -77% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 482 | -16% | -21% | 26% |
| 1 hour | Not trending | 678 | -23% | -32% | 28% |
| 1 hour | Graduated | 953 | -10% | -18% | 30% |
| 1 hour | Still bonding | 207 | -68% | -100% | 14% |
| 6 hours | Trending | 442 | -35% | -48% | 21% |
| 6 hours | Not trending | 614 | -42% | -57% | 23% |
| 6 hours | Graduated | 876 | -31% | -42% | 25% |
| 6 hours | Still bonding | 180 | -78% | -100% | 6% |
| 24 hours | Trending | 153 | -31% | -48% | 16% |
| 24 hours | Not trending | 190 | -44% | -56% | 19% |
| 24 hours | Graduated | 299 | -30% | -36% | 20% |
| 24 hours | Still bonding | 44 | -93% | -100% | 2% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 515 | -10% | -18% | 28% |
| 1 hour | Not copycat | 645 | -29% | -37% | 26% |
| 6 hours | Copycat | 464 | -36% | -47% | 21% |
| 6 hours | Not copycat | 592 | -41% | -61% | 23% |
| 24 hours | Copycat | 133 | -50% | -67% | 12% |
| 24 hours | Not copycat | 210 | -30% | -46% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 407 | -35% | -69% | -57% | -79% | -45% | -78% |
| skip: under … FOMO traders | 373 | -23% | -38% | +5274% | -63% | -54% | -78% |
| skip: top traders already selling | 346 | -26% | -41% | -49% | -68% | -67% | -85% |
| skip: coin is … min old | 222 | -7% | -13% | -21% | -27% | -14% | -55% |
| skip: market cap $… outside range | 169 | -4% | -2% | -3% | +2% | -11% | -7% |
| skip: liquidity only $… | 57 | -62% | -100% | -82% | -100% | -87% | -100% |
| skip: top traders only bought $… | 38 | -11% | -2% | -6% | +2% | -0% | -0% |
| skip: no DEX Screener price yet | 29 | - | - | - | - | - | - |
| skip: already holding it | 16 | +143% | +184% | -8% | -92% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | - | - | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
