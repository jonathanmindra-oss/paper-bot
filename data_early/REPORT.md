# Paper-trading scoreboard

Updated 2026-12-19 15:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $11.26 (-88.7%) = cash $11.26 + open coins $0.00 (started $100.00)
- Closed trades: 257 | wins 66 | open 0
- Profit: -$88.74 | average win +$3.96 | average loss -$1.83
- Profit without the single best trade: -$101.38
- How trades ended: stop loss 189, take profit 64, time limit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-19 01:50 | RATTLE | -$1.83 | stop loss (-91%) |
| 12-19 05:55 | SANTA | -$1.02 | stop loss (-50%) |
| 12-19 07:25 | TOGI | +$3.75 | take profit (+193%) |
| 12-19 08:35 | Horse | -$1.17 | stop loss (-58%) |
| 12-19 09:05 | coal | -$1.83 | stop loss (-91%) |
| 12-19 09:50 | ADINROSS | -$1.04 | stop loss (-51%) |
| 12-19 13:50 | PIKACHU | -$0.89 | stop loss (-43%) |
| 12-19 13:35 | RATTLESVM | -$0.85 | stop loss (-42%) |
| 12-19 13:55 | AwesomeFreeAi | -$1.61 | stop loss (-80%) |
| 12-19 15:10 | COMPUTE | -$1.04 | stop loss (-51%) |

**Alert scorecard** (13477 FOMO alerts logged, 257 bought; 5224 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12166 | -22% | -28% | 25% | +7% | -22% |
| 6 hours | 12093 | -35% | -54% | 19% | -26% | -35% |
| 24 hours | 11679 | +229% | -72% | 14% | -24% | +234% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4690 | -12% | -18% | 28% |
| 1 hour | Not trending | 7467 | -27% | -39% | 23% |
| 1 hour | Graduated | 9438 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2724 | -59% | -100% | 10% |
| 6 hours | Trending | 4663 | -29% | -42% | 20% |
| 6 hours | Not trending | 7421 | -39% | -63% | 18% |
| 6 hours | Graduated | 9387 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2702 | -67% | -100% | 7% |
| 24 hours | Trending | 4515 | -31% | -65% | 16% |
| 24 hours | Not trending | 7155 | +394% | -77% | 13% |
| 24 hours | Graduated | 9072 | -30% | -61% | 16% |
| 24 hours | Still bonding | 2603 | +1131% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4201 | -10% | -17% | 30% |
| 1 hour | Not copycat | 7965 | -28% | -37% | 23% |
| 6 hours | Copycat | 4184 | -24% | -41% | 22% |
| 6 hours | Not copycat | 7909 | -41% | -64% | 17% |
| 24 hours | Copycat | 4066 | -33% | -68% | 12% |
| 24 hours | Not copycat | 7613 | +369% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5224 | -18% | -29% | +306% | -61% | -44% | -80% |
| skip: only … top traders still holding | 4016 | -41% | -64% | -52% | -79% | -54% | -87% |
| skip: top traders already selling | 3743 | -19% | -40% | -37% | -67% | +886% | -82% |
| skip: coin is … min old | 2365 | -5% | -9% | -15% | -24% | -26% | -49% |
| skip: market cap $… outside range | 1241 | -5% | -2% | -11% | -8% | -15% | -22% |
| skip: liquidity only $… | 715 | -38% | -100% | -56% | -100% | -20% | -100% |
| skip: no DEX Screener price yet | 536 | - | - | - | - | - | - |
| skip: top traders only bought $… | 445 | -17% | -6% | -22% | -12% | -28% | -36% |
| skip: already holding it | 97 | +2% | -31% | -44% | -66% | -20% | -87% |
| skip: already up …% since the alert | 26 | -15% | -37% | -69% | -76% | -84% | -92% |
| skip: bought it recently | 25 | -1% | -34% | -45% | -63% | -66% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
