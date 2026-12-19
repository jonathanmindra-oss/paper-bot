# Paper-trading scoreboard

Updated 2026-12-19 15:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $11.59 (-88.4%) = cash $10.30 + open coins $1.29 (started $100.00)
- Closed trades: 256 | wins 66 | open 1
- Profit: -$87.70 | average win +$3.96 | average loss -$1.84
- Profit without the single best trade: -$100.34
- How trades ended: stop loss 188, take profit 64, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| COMPUTE | 12-19 14:15 | $2.00 | -35% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-19 01:15 | Shonen | -$1.41 | stop loss (-70%) |
| 12-19 01:50 | RATTLE | -$1.83 | stop loss (-91%) |
| 12-19 05:55 | SANTA | -$1.02 | stop loss (-50%) |
| 12-19 07:25 | TOGI | +$3.75 | take profit (+193%) |
| 12-19 08:35 | Horse | -$1.17 | stop loss (-58%) |
| 12-19 09:05 | coal | -$1.83 | stop loss (-91%) |
| 12-19 09:50 | ADINROSS | -$1.04 | stop loss (-51%) |
| 12-19 13:50 | PIKACHU | -$0.89 | stop loss (-43%) |
| 12-19 13:35 | RATTLESVM | -$0.85 | stop loss (-42%) |
| 12-19 13:55 | AwesomeFreeAi | -$1.61 | stop loss (-80%) |

**Alert scorecard** (13468 FOMO alerts logged, 257 bought; 5218 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12161 | -22% | -28% | 25% | +8% | -22% |
| 6 hours | 12084 | -35% | -54% | 19% | -26% | -35% |
| 24 hours | 11668 | +229% | -72% | 14% | -24% | +235% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4689 | -12% | -18% | 28% |
| 1 hour | Not trending | 7463 | -27% | -39% | 23% |
| 1 hour | Graduated | 9436 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2721 | -59% | -100% | 10% |
| 6 hours | Trending | 4660 | -29% | -42% | 20% |
| 6 hours | Not trending | 7415 | -39% | -63% | 18% |
| 6 hours | Graduated | 9381 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2699 | -67% | -100% | 7% |
| 24 hours | Trending | 4512 | -31% | -65% | 16% |
| 24 hours | Not trending | 7147 | +394% | -77% | 13% |
| 24 hours | Graduated | 9065 | -30% | -61% | 16% |
| 24 hours | Still bonding | 2599 | +1133% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4201 | -10% | -17% | 30% |
| 1 hour | Not copycat | 7960 | -28% | -37% | 23% |
| 6 hours | Copycat | 4184 | -24% | -41% | 22% |
| 6 hours | Not copycat | 7900 | -41% | -64% | 17% |
| 24 hours | Copycat | 4063 | -33% | -68% | 12% |
| 24 hours | Not copycat | 7605 | +370% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5218 | -18% | -29% | +306% | -61% | -44% | -80% |
| skip: only … top traders still holding | 4010 | -41% | -64% | -52% | -79% | -54% | -87% |
| skip: top traders already selling | 3741 | -19% | -40% | -37% | -67% | +887% | -82% |
| skip: coin is … min old | 2364 | -5% | -9% | -15% | -24% | -26% | -49% |
| skip: market cap $… outside range | 1241 | -5% | -2% | -11% | -8% | -15% | -22% |
| skip: liquidity only $… | 715 | -38% | -100% | -56% | -100% | -20% | -100% |
| skip: no DEX Screener price yet | 536 | - | - | - | - | - | - |
| skip: top traders only bought $… | 445 | -17% | -6% | -22% | -12% | -28% | -37% |
| skip: already holding it | 97 | +2% | -31% | -44% | -65% | -20% | -87% |
| skip: already up …% since the alert | 26 | -15% | -37% | -69% | -76% | -84% | -92% |
| skip: bought it recently | 25 | -1% | -34% | -45% | -63% | -66% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
