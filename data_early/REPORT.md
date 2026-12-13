# Paper-trading scoreboard

Updated 2026-12-13 13:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $31.96 (-68.0%) = cash $27.28 + open coins $4.68 (started $100.00)
- Closed trades: 167 | wins 43 | open 2
- Profit: -$68.72 | average win +$4.57 | average loss -$2.14
- Profit without the single best trade: -$81.36
- How trades ended: stop loss 123, take profit 42, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| FUCKOFF | 12-13 13:10 | $2.00 | +58% |
| PUMEGLE | 12-13 13:35 | $2.00 | -23% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-12 20:25 | BINARY | -$1.26 | stop loss (-55%) |
| 12-12 19:45 | Reservoir | -$1.83 | stop loss (-80%) |
| 12-12 22:55 | GAS | -$1.36 | stop loss (-61%) |
| 12-12 22:35 | AUAI | -$0.98 | stop loss (-43%) |
| 12-12 23:30 | NWB | -$1.17 | stop loss (-56%) |
| 12-13 02:35 | Bankpocalypse | -$1.09 | stop loss (-53%) |
| 12-13 09:35 | Floor | -$0.84 | stop loss (-41%) |
| 12-13 10:40 | Linda | -$0.87 | stop loss (-42%) |
| 12-13 10:50 | BOUNCER | +$2.68 | take profit (+139%) |
| 12-13 12:50 | STAY | -$1.73 | stop loss (-86%) |

**Alert scorecard** (8394 FOMO alerts logged, 169 bought; 3153 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7588 | -23% | -30% | 25% | +14% | -23% |
| 6 hours | 7527 | -37% | -56% | 19% | -29% | -38% |
| 24 hours | 7059 | -42% | -74% | 13% | -20% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3023 | -14% | -20% | 28% |
| 1 hour | Not trending | 4561 | -28% | -41% | 24% |
| 1 hour | Graduated | 5919 | -13% | -18% | 30% |
| 1 hour | Still bonding | 1665 | -58% | -100% | 10% |
| 6 hours | Trending | 2989 | -32% | -46% | 20% |
| 6 hours | Not trending | 4534 | -41% | -64% | 18% |
| 6 hours | Graduated | 5866 | -29% | -42% | 22% |
| 6 hours | Still bonding | 1657 | -66% | -100% | 8% |
| 24 hours | Trending | 2784 | -36% | -68% | 14% |
| 24 hours | Not trending | 4271 | -46% | -78% | 13% |
| 24 hours | Graduated | 5488 | -35% | -63% | 15% |
| 24 hours | Still bonding | 1567 | -69% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2713 | -12% | -17% | 31% |
| 1 hour | Not copycat | 4875 | -29% | -40% | 22% |
| 6 hours | Copycat | 2706 | -28% | -41% | 22% |
| 6 hours | Not copycat | 4821 | -43% | -66% | 17% |
| 24 hours | Copycat | 2556 | -31% | -68% | 12% |
| 24 hours | Not copycat | 4503 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3153 | -18% | -33% | +520% | -68% | -44% | -85% |
| skip: only … top traders still holding | 2603 | -41% | -64% | -54% | -79% | -52% | -86% |
| skip: top traders already selling | 2320 | -25% | -41% | -43% | -69% | -54% | -82% |
| skip: coin is … min old | 1417 | -4% | -9% | -17% | -26% | -23% | -51% |
| skip: market cap $… outside range | 751 | -4% | -1% | -10% | -6% | -19% | -17% |
| skip: liquidity only $… | 434 | -26% | -100% | -47% | -100% | -49% | -100% |
| skip: no DEX Screener price yet | 298 | - | - | - | - | - | - |
| skip: top traders only bought $… | 298 | -21% | -5% | -23% | -10% | -30% | -32% |
| skip: already holding it | 58 | +25% | -27% | -44% | -73% | +8% | -89% |
| skip: already up …% since the alert | 19 | -17% | -51% | -77% | -87% | -88% | -93% |
| skip: bought it recently | 19 | -16% | -41% | -53% | -63% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
