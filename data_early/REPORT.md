# Paper-trading scoreboard

Updated 2026-12-04 18:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $98.20 (-1.8%) = cash $81.28 + open coins $16.92 (started $100.00)
- Closed trades: 32 | wins 10 | open 3
- Profit: +$0.51 | average win +$8.12 | average loss -$3.67
- Profit without the single best trade: -$12.13
- How trades ended: stop loss 22, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | -10% |
| CHAIN | 12-04 16:10 | $6.22 | -23% |
| HANUKKOIN | 12-04 18:30 | $6.03 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 06:15 | Jesus | +$6.62 | take profit (+111%) |
| 12-04 12:35 | Speter | +$9.57 | take profit (+150%) |
| 12-04 12:55 | Lucy | -$3.35 | stop loss (-50%) |
| 12-04 12:40 | Doomo | -$3.07 | stop loss (-46%) |
| 12-04 13:55 | Blindbench | -$4.07 | stop loss (-59%) |
| 12-04 14:00 | AEQUOR | +$6.59 | take profit (+101%) |
| 12-04 15:40 | Huss | -$3.89 | stop loss (-55%) |
| 12-04 14:50 | Jesus | -$4.77 | stop loss (-68%) |
| 12-04 15:05 | JESUS | -$3.08 | stop loss (-43%) |
| 12-04 18:05 | ARC | -$3.24 | stop loss (-51%) |

**Alert scorecard** (1453 FOMO alerts logged, 35 bought; 421 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1315 | -23% | -29% | 25% | +3% | -24% |
| 6 hours | 1116 | -40% | -54% | 22% | -26% | -40% |
| 24 hours | 478 | -42% | -61% | 16% | -76% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 545 | -19% | -23% | 24% |
| 1 hour | Not trending | 770 | -26% | -37% | 26% |
| 1 hour | Graduated | 1060 | -12% | -20% | 29% |
| 1 hour | Still bonding | 255 | -70% | -100% | 11% |
| 6 hours | Trending | 468 | -36% | -49% | 20% |
| 6 hours | Not trending | 648 | -43% | -59% | 23% |
| 6 hours | Graduated | 920 | -32% | -42% | 25% |
| 6 hours | Still bonding | 196 | -80% | -100% | 6% |
| 24 hours | Trending | 214 | -34% | -60% | 15% |
| 24 hours | Not trending | 264 | -48% | -61% | 16% |
| 24 hours | Graduated | 408 | -34% | -49% | 18% |
| 24 hours | Still bonding | 70 | -90% | -100% | 4% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 580 | -11% | -18% | 28% |
| 1 hour | Not copycat | 735 | -33% | -43% | 23% |
| 6 hours | Copycat | 495 | -37% | -47% | 20% |
| 6 hours | Not copycat | 621 | -42% | -62% | 23% |
| 24 hours | Copycat | 207 | -54% | -70% | 10% |
| 24 hours | Not copycat | 271 | -32% | -55% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 458 | -40% | -72% | -58% | -80% | -57% | -79% |
| skip: under … FOMO traders | 421 | -21% | -39% | +5084% | -65% | -59% | -84% |
| skip: top traders already selling | 366 | -27% | -40% | -50% | -69% | -68% | -85% |
| skip: coin is … min old | 248 | -7% | -14% | -21% | -27% | -9% | -46% |
| skip: market cap $… outside range | 178 | -4% | -2% | -4% | -0% | -11% | -7% |
| skip: liquidity only $… | 63 | -66% | -100% | -82% | -100% | -82% | -100% |
| skip: top traders only bought $… | 45 | -11% | -3% | -9% | +0% | -3% | -4% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +88% | -18% | -8% | -92% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
