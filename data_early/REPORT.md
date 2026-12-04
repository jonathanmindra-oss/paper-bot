# Paper-trading scoreboard

Updated 2026-12-04 17:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $102.68 (+2.7%) = cash $84.33 + open coins $18.35 (started $100.00)
- Closed trades: 31 | wins 10 | open 3
- Profit: +$3.75 | average win +$8.12 | average loss -$3.69
- Profit without the single best trade: -$8.89
- How trades ended: stop loss 21, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | +9% |
| CHAIN | 12-04 16:10 | $6.22 | -12% |
| ARC | 12-04 17:45 | $6.22 | -14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 05:45 | BUFFETT | +$6.91 | take profit (+124%) |
| 12-04 06:15 | Jesus | +$6.62 | take profit (+111%) |
| 12-04 12:35 | Speter | +$9.57 | take profit (+150%) |
| 12-04 12:55 | Lucy | -$3.35 | stop loss (-50%) |
| 12-04 12:40 | Doomo | -$3.07 | stop loss (-46%) |
| 12-04 13:55 | Blindbench | -$4.07 | stop loss (-59%) |
| 12-04 14:00 | AEQUOR | +$6.59 | take profit (+101%) |
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |

**Alert scorecard** (1428 FOMO alerts logged, 34 bought; 402 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1295 | -24% | -30% | 25% | +3% | -24% |
| 6 hours | 1096 | -39% | -53% | 22% | -23% | -40% |
| 24 hours | 446 | -42% | -60% | 15% | -76% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 536 | -19% | -23% | 24% |
| 1 hour | Not trending | 759 | -27% | -38% | 26% |
| 1 hour | Graduated | 1042 | -12% | -20% | 29% |
| 1 hour | Still bonding | 253 | -73% | -100% | 11% |
| 6 hours | Trending | 460 | -35% | -48% | 20% |
| 6 hours | Not trending | 636 | -42% | -57% | 23% |
| 6 hours | Graduated | 907 | -31% | -42% | 25% |
| 6 hours | Still bonding | 189 | -79% | -100% | 6% |
| 24 hours | Trending | 198 | -32% | -56% | 15% |
| 24 hours | Not trending | 248 | -49% | -61% | 16% |
| 24 hours | Graduated | 381 | -33% | -46% | 18% |
| 24 hours | Still bonding | 65 | -93% | -100% | 2% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 572 | -12% | -19% | 28% |
| 1 hour | Not copycat | 723 | -33% | -44% | 23% |
| 6 hours | Copycat | 489 | -37% | -47% | 20% |
| 6 hours | Not copycat | 607 | -41% | -61% | 23% |
| 24 hours | Copycat | 194 | -54% | -70% | 9% |
| 24 hours | Not copycat | 252 | -32% | -53% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 448 | -42% | -74% | -57% | -79% | -54% | -80% |
| skip: under … FOMO traders | 402 | -21% | -39% | +5099% | -64% | -58% | -83% |
| skip: top traders already selling | 357 | -27% | -40% | -50% | -69% | -69% | -85% |
| skip: coin is … min old | 244 | -8% | -14% | -21% | -27% | -10% | -47% |
| skip: market cap $… outside range | 178 | -4% | -2% | -4% | +0% | -12% | -7% |
| skip: liquidity only $… | 62 | -66% | -100% | -82% | -100% | -89% | -100% |
| skip: top traders only bought $… | 45 | -11% | -3% | -9% | +0% | -3% | -4% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +88% | -18% | -8% | -92% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
