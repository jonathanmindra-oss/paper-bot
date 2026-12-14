# Paper-trading scoreboard

Updated 2026-12-14 05:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $27.87 (-72.1%) = cash $24.81 + open coins $3.06 (started $100.00)
- Closed trades: 175 | wins 45 | open 2
- Profit: -$71.19 | average win +$4.47 | average loss -$2.09
- Profit without the single best trade: -$83.83
- How trades ended: stop loss 129, take profit 44, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| RUNEX | 12-14 02:25 | $2.00 | -10% |
| Thingy-Bob | 12-14 04:35 | $2.00 | -36% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-13 10:50 | BOUNCER | +$2.68 | take profit (+139%) |
| 12-13 12:50 | STAY | -$1.73 | stop loss (-86%) |
| 12-13 14:20 | FUCKOFF | -$1.29 | stop loss (-64%) |
| 12-13 13:50 | PUMEGLE | -$1.02 | stop loss (-50%) |
| 12-13 20:45 | STARKY | -$1.30 | stop loss (-64%) |
| 12-13 23:55 | LIVING | -$0.85 | stop loss (-41%) |
| 12-13 23:35 | Accord | -$1.62 | stop loss (-80%) |
| 12-14 01:45 | Calypshit | +$2.16 | take profit (+112%) |
| 12-14 03:00 | ANIME | +$2.41 | take profit (+125%) |
| 12-14 03:05 | CHESHIRE | -$0.96 | stop loss (-47%) |

**Alert scorecard** (9074 FOMO alerts logged, 177 bought; 3368 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8186 | -23% | -30% | 26% | +11% | -23% |
| 6 hours | 7965 | -36% | -56% | 19% | -31% | -37% |
| 24 hours | 7468 | -42% | -74% | 13% | -22% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3221 | -13% | -19% | 29% |
| 1 hour | Not trending | 4961 | -29% | -41% | 24% |
| 1 hour | Graduated | 6307 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1875 | -59% | -100% | 10% |
| 6 hours | Trending | 3167 | -31% | -45% | 20% |
| 6 hours | Not trending | 4794 | -40% | -64% | 18% |
| 6 hours | Graduated | 6194 | -29% | -41% | 22% |
| 6 hours | Still bonding | 1767 | -64% | -100% | 8% |
| 24 hours | Trending | 2967 | -37% | -69% | 14% |
| 24 hours | Not trending | 4497 | -46% | -78% | 13% |
| 24 hours | Graduated | 5821 | -35% | -64% | 15% |
| 24 hours | Still bonding | 1643 | -69% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2894 | -11% | -17% | 31% |
| 1 hour | Not copycat | 5292 | -29% | -39% | 23% |
| 6 hours | Copycat | 2827 | -27% | -41% | 23% |
| 6 hours | Not copycat | 5138 | -42% | -66% | 17% |
| 24 hours | Copycat | 2692 | -31% | -69% | 12% |
| 24 hours | Not copycat | 4776 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3368 | -18% | -32% | +492% | -68% | -44% | -85% |
| skip: only … top traders still holding | 2775 | -41% | -63% | -51% | -79% | -53% | -86% |
| skip: top traders already selling | 2527 | -24% | -41% | -42% | -68% | -54% | -82% |
| skip: coin is … min old | 1553 | -4% | -9% | -16% | -26% | -26% | -53% |
| skip: market cap $… outside range | 800 | -4% | -1% | -10% | -6% | -12% | -17% |
| skip: liquidity only $… | 475 | -32% | -100% | -50% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 344 | - | - | - | - | - | - |
| skip: top traders only bought $… | 314 | -22% | -5% | -23% | -9% | -30% | -32% |
| skip: already holding it | 61 | +18% | -34% | -48% | -76% | +3% | -88% |
| skip: already up …% since the alert | 20 | -12% | -44% | -77% | -87% | -89% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -56% | -68% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
