# Paper-trading scoreboard

Updated 2026-12-14 07:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $30.27 (-69.7%) = cash $24.52 + open coins $5.75 (started $100.00)
- Closed trades: 178 | wins 46 | open 2
- Profit: -$71.48 | average win +$4.42 | average loss -$2.08
- Profit without the single best trade: -$84.12
- How trades ended: stop loss 131, take profit 45, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| RUNEX | 12-14 02:25 | $2.00 | +24% |
| RUNE | 12-14 07:00 | $2.00 | +65% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-13 13:50 | PUMEGLE | -$1.02 | stop loss (-50%) |
| 12-13 20:45 | STARKY | -$1.30 | stop loss (-64%) |
| 12-13 23:55 | LIVING | -$0.85 | stop loss (-41%) |
| 12-13 23:35 | Accord | -$1.62 | stop loss (-80%) |
| 12-14 01:45 | Calypshit | +$2.16 | take profit (+112%) |
| 12-14 03:00 | ANIME | +$2.41 | take profit (+125%) |
| 12-14 03:05 | CHESHIRE | -$0.96 | stop loss (-47%) |
| 12-14 05:10 | Thingy-Bob | -$0.86 | stop loss (-42%) |
| 12-14 05:35 | ECHO | +$2.13 | take profit (+110%) |
| 12-14 06:20 | INSCRIBE | -$1.56 | stop loss (-78%) |

**Alert scorecard** (9162 FOMO alerts logged, 180 bought; 3402 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8265 | -23% | -30% | 26% | +10% | -24% |
| 6 hours | 8061 | -37% | -56% | 19% | -32% | -37% |
| 24 hours | 7526 | -43% | -75% | 13% | -22% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3233 | -13% | -19% | 29% |
| 1 hour | Not trending | 5028 | -29% | -42% | 23% |
| 1 hour | Graduated | 6330 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1931 | -60% | -100% | 10% |
| 6 hours | Trending | 3190 | -31% | -45% | 20% |
| 6 hours | Not trending | 4867 | -40% | -65% | 18% |
| 6 hours | Graduated | 6245 | -29% | -41% | 22% |
| 6 hours | Still bonding | 1812 | -64% | -100% | 8% |
| 24 hours | Trending | 2989 | -38% | -69% | 14% |
| 24 hours | Not trending | 4533 | -46% | -79% | 12% |
| 24 hours | Graduated | 5865 | -35% | -65% | 15% |
| 24 hours | Still bonding | 1657 | -70% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2922 | -11% | -17% | 31% |
| 1 hour | Not copycat | 5343 | -29% | -40% | 23% |
| 6 hours | Copycat | 2860 | -27% | -41% | 23% |
| 6 hours | Not copycat | 5201 | -42% | -66% | 17% |
| 24 hours | Copycat | 2706 | -31% | -70% | 12% |
| 24 hours | Not copycat | 4820 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3402 | -18% | -32% | +487% | -68% | -44% | -85% |
| skip: only … top traders still holding | 2811 | -41% | -64% | -51% | -79% | -53% | -86% |
| skip: top traders already selling | 2536 | -25% | -41% | -43% | -68% | -55% | -82% |
| skip: coin is … min old | 1569 | -4% | -9% | -15% | -26% | -26% | -53% |
| skip: market cap $… outside range | 807 | -4% | -1% | -10% | -6% | -12% | -17% |
| skip: liquidity only $… | 482 | -33% | -100% | -51% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 350 | - | - | - | - | - | - |
| skip: top traders only bought $… | 315 | -22% | -5% | -23% | -9% | -30% | -32% |
| skip: already holding it | 64 | +16% | -35% | -48% | -76% | +3% | -88% |
| skip: already up …% since the alert | 20 | -12% | -44% | -77% | -87% | -90% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -56% | -68% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
