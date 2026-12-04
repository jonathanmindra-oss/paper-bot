# Paper-trading scoreboard

Updated 2026-12-04 16:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $105.97 (+6.0%) = cash $96.77 + open coins $9.20 (started $100.00)
- Closed trades: 31 | wins 10 | open 1
- Profit: +$3.75 | average win +$8.12 | average loss -$3.69
- Profit without the single best trade: -$8.89
- How trades ended: stop loss 21, take profit 10

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | +33% |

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

**Alert scorecard** (1366 FOMO alerts logged, 32 bought; 380 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1211 | -22% | -28% | 26% | +3% | -22% |
| 6 hours | 1066 | -39% | -53% | 22% | -23% | -39% |
| 24 hours | 357 | -38% | -53% | 17% | -77% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 501 | -17% | -22% | 25% |
| 1 hour | Not trending | 710 | -25% | -36% | 27% |
| 1 hour | Graduated | 992 | -11% | -20% | 29% |
| 1 hour | Still bonding | 219 | -70% | -100% | 13% |
| 6 hours | Trending | 444 | -35% | -48% | 21% |
| 6 hours | Not trending | 622 | -42% | -57% | 23% |
| 6 hours | Graduated | 884 | -31% | -42% | 26% |
| 6 hours | Still bonding | 182 | -78% | -100% | 6% |
| 24 hours | Trending | 165 | -32% | -48% | 15% |
| 24 hours | Not trending | 192 | -43% | -55% | 20% |
| 24 hours | Graduated | 313 | -31% | -39% | 19% |
| 24 hours | Still bonding | 44 | -93% | -100% | 2% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 543 | -11% | -19% | 28% |
| 1 hour | Not copycat | 668 | -30% | -40% | 25% |
| 6 hours | Copycat | 468 | -36% | -46% | 21% |
| 6 hours | Not copycat | 598 | -41% | -60% | 23% |
| 24 hours | Copycat | 142 | -50% | -61% | 11% |
| 24 hours | Not copycat | 215 | -31% | -46% | 21% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 421 | -38% | -68% | -57% | -79% | -45% | -78% |
| skip: under … FOMO traders | 380 | -19% | -38% | +5225% | -64% | -54% | -79% |
| skip: top traders already selling | 350 | -27% | -41% | -49% | -67% | -67% | -85% |
| skip: coin is … min old | 230 | -6% | -13% | -21% | -27% | -16% | -53% |
| skip: market cap $… outside range | 173 | -4% | -2% | -3% | +1% | -11% | -7% |
| skip: liquidity only $… | 60 | -61% | -100% | -82% | -100% | -87% | -100% |
| skip: top traders only bought $… | 44 | -11% | -2% | -9% | +0% | -0% | -0% |
| skip: no DEX Screener price yet | 30 | - | - | - | - | - | - |
| skip: already holding it | 16 | +94% | +11% | -8% | -92% | -95% | -95% |
| skip: big-name copycat (…) | 5 | -65% | -67% | - | - | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
