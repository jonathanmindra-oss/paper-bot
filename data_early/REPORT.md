# Paper-trading scoreboard

Updated 2026-12-04 18:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $98.41 (-1.6%) = cash $87.31 + open coins $11.10 (started $100.00)
- Closed trades: 32 | wins 10 | open 2
- Profit: +$0.51 | average win +$8.12 | average loss -$3.67
- Profit without the single best trade: -$12.13
- How trades ended: stop loss 22, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | -10% |
| CHAIN | 12-04 16:10 | $6.22 | -21% |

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

**Alert scorecard** (1436 FOMO alerts logged, 34 bought; 415 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1305 | -24% | -29% | 25% | +3% | -24% |
| 6 hours | 1103 | -40% | -53% | 22% | -23% | -40% |
| 24 hours | 468 | -42% | -60% | 16% | -76% | -41% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 541 | -19% | -22% | 24% |
| 1 hour | Not trending | 764 | -27% | -38% | 26% |
| 1 hour | Graduated | 1052 | -12% | -20% | 29% |
| 1 hour | Still bonding | 253 | -73% | -100% | 11% |
| 6 hours | Trending | 464 | -36% | -48% | 20% |
| 6 hours | Not trending | 639 | -42% | -58% | 23% |
| 6 hours | Graduated | 912 | -31% | -42% | 25% |
| 6 hours | Still bonding | 191 | -79% | -100% | 6% |
| 24 hours | Trending | 208 | -33% | -57% | 15% |
| 24 hours | Not trending | 260 | -49% | -61% | 16% |
| 24 hours | Graduated | 400 | -34% | -48% | 18% |
| 24 hours | Still bonding | 68 | -92% | -100% | 3% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 576 | -12% | -18% | 28% |
| 1 hour | Not copycat | 729 | -33% | -43% | 23% |
| 6 hours | Copycat | 490 | -37% | -47% | 20% |
| 6 hours | Not copycat | 613 | -42% | -61% | 23% |
| 24 hours | Copycat | 206 | -54% | -70% | 10% |
| 24 hours | Not copycat | 262 | -32% | -54% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 451 | -42% | -73% | -58% | -79% | -56% | -78% |
| skip: under … FOMO traders | 415 | -21% | -39% | +5084% | -65% | -59% | -84% |
| skip: top traders already selling | 360 | -27% | -40% | -50% | -69% | -67% | -85% |
| skip: coin is … min old | 245 | -7% | -14% | -21% | -27% | -10% | -47% |
| skip: market cap $… outside range | 178 | -4% | -2% | -3% | +0% | -11% | -7% |
| skip: liquidity only $… | 63 | -66% | -100% | -82% | -100% | -89% | -100% |
| skip: top traders only bought $… | 45 | -11% | -3% | -9% | +0% | -3% | -4% |
| skip: no DEX Screener price yet | 33 | - | - | - | - | - | - |
| skip: already holding it | 17 | +88% | -18% | -8% | -92% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | -91% | -92% | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
