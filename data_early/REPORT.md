# Paper-trading scoreboard

Updated 2026-12-13 23:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $27.61 (-72.4%) = cash $23.67 + open coins $3.94 (started $100.00)
- Closed trades: 170 | wins 43 | open 2
- Profit: -$72.33 | average win +$4.57 | average loss -$2.12
- Profit without the single best trade: -$84.97
- How trades ended: stop loss 126, take profit 42, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| LIVING | 12-13 23:30 | $2.00 | -1% |
| Accord | 12-13 23:30 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-12 22:35 | AUAI | -$0.98 | stop loss (-43%) |
| 12-12 23:30 | NWB | -$1.17 | stop loss (-56%) |
| 12-13 02:35 | Bankpocalypse | -$1.09 | stop loss (-53%) |
| 12-13 09:35 | Floor | -$0.84 | stop loss (-41%) |
| 12-13 10:40 | Linda | -$0.87 | stop loss (-42%) |
| 12-13 10:50 | BOUNCER | +$2.68 | take profit (+139%) |
| 12-13 12:50 | STAY | -$1.73 | stop loss (-86%) |
| 12-13 14:20 | FUCKOFF | -$1.29 | stop loss (-64%) |
| 12-13 13:50 | PUMEGLE | -$1.02 | stop loss (-50%) |
| 12-13 20:45 | STARKY | -$1.30 | stop loss (-64%) |

**Alert scorecard** (8826 FOMO alerts logged, 172 bought; 3295 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7940 | -22% | -30% | 26% | +13% | -23% |
| 6 hours | 7737 | -37% | -56% | 19% | -31% | -37% |
| 24 hours | 7313 | -42% | -74% | 13% | -21% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3161 | -13% | -19% | 29% |
| 1 hour | Not trending | 4775 | -28% | -41% | 24% |
| 1 hour | Graduated | 6175 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1761 | -59% | -100% | 10% |
| 6 hours | Trending | 3074 | -32% | -47% | 20% |
| 6 hours | Not trending | 4659 | -40% | -64% | 18% |
| 6 hours | Graduated | 6017 | -30% | -42% | 22% |
| 6 hours | Still bonding | 1716 | -63% | -100% | 8% |
| 24 hours | Trending | 2893 | -37% | -68% | 14% |
| 24 hours | Not trending | 4416 | -45% | -78% | 13% |
| 24 hours | Graduated | 5697 | -34% | -64% | 15% |
| 24 hours | Still bonding | 1612 | -69% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2820 | -11% | -17% | 31% |
| 1 hour | Not copycat | 5120 | -29% | -40% | 23% |
| 6 hours | Copycat | 2752 | -28% | -42% | 22% |
| 6 hours | Not copycat | 4985 | -42% | -66% | 16% |
| 24 hours | Copycat | 2635 | -30% | -69% | 12% |
| 24 hours | Not copycat | 4678 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3295 | -18% | -32% | +504% | -68% | -44% | -84% |
| skip: only … top traders still holding | 2715 | -40% | -63% | -51% | -79% | -53% | -87% |
| skip: top traders already selling | 2447 | -24% | -40% | -43% | -69% | -54% | -82% |
| skip: coin is … min old | 1505 | -4% | -9% | -17% | -26% | -25% | -52% |
| skip: market cap $… outside range | 785 | -4% | -1% | -10% | -6% | -11% | -16% |
| skip: liquidity only $… | 454 | -30% | -100% | -49% | -100% | -50% | -100% |
| skip: no DEX Screener price yet | 333 | - | - | - | - | - | - |
| skip: top traders only bought $… | 309 | -22% | -5% | -23% | -10% | -30% | -33% |
| skip: already holding it | 60 | +19% | -35% | -47% | -74% | +6% | -89% |
| skip: already up …% since the alert | 19 | -17% | -51% | -77% | -87% | -88% | -93% |
| skip: bought it recently | 19 | -16% | -41% | -56% | -68% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
