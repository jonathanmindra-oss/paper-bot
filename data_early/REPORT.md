# Paper-trading scoreboard

Updated 2026-12-04 19:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $98.46 (-1.5%) = cash $81.28 + open coins $17.18 (started $100.00)
- Closed trades: 32 | wins 10 | open 3
- Profit: +$0.51 | average win +$8.12 | average loss -$3.67
- Profit without the single best trade: -$12.13
- How trades ended: stop loss 22, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | +2% |
| CHAIN | 12-04 16:10 | $6.22 | -16% |
| HANUKKOIN | 12-04 18:30 | $6.03 | -18% |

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

**Alert scorecard** (1479 FOMO alerts logged, 35 bought; 431 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1332 | -23% | -30% | 25% | +2% | -24% |
| 6 hours | 1127 | -40% | -54% | 21% | -25% | -41% |
| 24 hours | 499 | -41% | -60% | 17% | -76% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 553 | -19% | -23% | 24% |
| 1 hour | Not trending | 779 | -27% | -38% | 26% |
| 1 hour | Graduated | 1072 | -12% | -20% | 29% |
| 1 hour | Still bonding | 260 | -71% | -100% | 11% |
| 6 hours | Trending | 471 | -36% | -49% | 20% |
| 6 hours | Not trending | 656 | -43% | -58% | 22% |
| 6 hours | Graduated | 929 | -32% | -42% | 25% |
| 6 hours | Still bonding | 198 | -80% | -100% | 6% |
| 24 hours | Trending | 223 | -34% | -60% | 16% |
| 24 hours | Not trending | 276 | -47% | -60% | 17% |
| 24 hours | Graduated | 424 | -34% | -49% | 18% |
| 24 hours | Still bonding | 75 | -85% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 586 | -12% | -19% | 28% |
| 1 hour | Not copycat | 746 | -33% | -43% | 23% |
| 6 hours | Copycat | 501 | -37% | -47% | 20% |
| 6 hours | Not copycat | 626 | -42% | -62% | 22% |
| 24 hours | Copycat | 214 | -53% | -68% | 11% |
| 24 hours | Not copycat | 285 | -32% | -54% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 468 | -40% | -72% | -59% | -80% | -57% | -79% |
| skip: under … FOMO traders | 431 | -20% | -38% | +4980% | -65% | -59% | -84% |
| skip: top traders already selling | 375 | -27% | -40% | -50% | -68% | -69% | -86% |
| skip: coin is … min old | 249 | -8% | -14% | -22% | -30% | -10% | -42% |
| skip: market cap $… outside range | 181 | -4% | -2% | -4% | -0% | -10% | -6% |
| skip: liquidity only $… | 65 | -66% | -100% | -82% | -100% | -82% | -100% |
| skip: top traders only bought $… | 46 | -13% | -3% | -9% | +0% | -3% | -4% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +88% | -18% | -8% | -92% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
