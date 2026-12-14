# Paper-trading scoreboard

Updated 2026-12-14 04:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $28.63 (-71.4%) = cash $24.81 + open coins $3.82 (started $100.00)
- Closed trades: 175 | wins 45 | open 2
- Profit: -$71.19 | average win +$4.47 | average loss -$2.09
- Profit without the single best trade: -$83.83
- How trades ended: stop loss 129, take profit 44, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| RUNEX | 12-14 02:25 | $2.00 | -35% |
| Thingy-Bob | 12-14 04:35 | $2.00 | +27% |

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

**Alert scorecard** (9058 FOMO alerts logged, 177 bought; 3362 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8168 | -23% | -30% | 26% | +11% | -23% |
| 6 hours | 7948 | -36% | -56% | 19% | -31% | -37% |
| 24 hours | 7452 | -42% | -74% | 13% | -22% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3219 | -13% | -19% | 29% |
| 1 hour | Not trending | 4945 | -29% | -41% | 24% |
| 1 hour | Graduated | 6303 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1861 | -59% | -100% | 10% |
| 6 hours | Trending | 3163 | -31% | -45% | 20% |
| 6 hours | Not trending | 4781 | -40% | -64% | 18% |
| 6 hours | Graduated | 6183 | -29% | -41% | 22% |
| 6 hours | Still bonding | 1761 | -64% | -100% | 8% |
| 24 hours | Trending | 2955 | -37% | -69% | 14% |
| 24 hours | Not trending | 4493 | -46% | -78% | 13% |
| 24 hours | Graduated | 5807 | -35% | -64% | 15% |
| 24 hours | Still bonding | 1641 | -69% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2889 | -11% | -17% | 31% |
| 1 hour | Not copycat | 5279 | -29% | -39% | 23% |
| 6 hours | Copycat | 2824 | -27% | -41% | 23% |
| 6 hours | Not copycat | 5124 | -42% | -66% | 17% |
| 24 hours | Copycat | 2684 | -31% | -69% | 12% |
| 24 hours | Not copycat | 4768 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3362 | -18% | -33% | +493% | -68% | -44% | -85% |
| skip: only … top traders still holding | 2771 | -41% | -63% | -51% | -79% | -53% | -86% |
| skip: top traders already selling | 2517 | -24% | -41% | -42% | -68% | -54% | -82% |
| skip: coin is … min old | 1553 | -4% | -9% | -16% | -26% | -26% | -53% |
| skip: market cap $… outside range | 800 | -4% | -1% | -10% | -6% | -12% | -17% |
| skip: liquidity only $… | 474 | -32% | -100% | -50% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 343 | - | - | - | - | - | - |
| skip: top traders only bought $… | 314 | -22% | -5% | -23% | -9% | -30% | -32% |
| skip: already holding it | 61 | +18% | -34% | -48% | -76% | +3% | -88% |
| skip: already up …% since the alert | 20 | -12% | -44% | -77% | -87% | -89% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -56% | -68% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
