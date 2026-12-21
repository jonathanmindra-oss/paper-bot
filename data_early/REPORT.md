# Paper-trading scoreboard

Updated 2026-12-21 03:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $17.13 (-82.9%) = cash $14.68 + open coins $2.45 (started $100.00)
- Closed trades: 284 | wins 74 | open 1
- Profit: -$83.32 | average win +$3.94 | average loss -$1.79
- Profit without the single best trade: -$95.96
- How trades ended: stop loss 208, take profit 72, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Orbit | 12-21 02:45 | $2.00 | +23% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-20 13:10 | DOR | -$1.62 | stop loss (-81%) |
| 12-20 16:30 | NISEAI | +$10.83 | take profit (+555%) |
| 12-20 18:00 | R3D | -$0.88 | stop loss (-43%) |
| 12-20 18:50 | RUNES | +$2.21 | take profit (+115%) |
| 12-20 21:25 | BITCOIN | -$0.89 | stop loss (-43%) |
| 12-20 21:35 | Hoppy | +$2.27 | take profit (+118%) |
| 12-20 22:45 | InkLaunch | +$3.86 | take profit (+199%) |
| 12-21 00:10 | Pumpai | -$1.87 | stop loss (-93%) |
| 12-21 01:30 | OPENFACE | -$1.37 | stop loss (-68%) |
| 12-21 01:49 | PABLITO | -$1.91 | stop loss (-96%) |

**Alert scorecard** (14735 FOMO alerts logged, 285 bought; 5782 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 13306 | -21% | -28% | 25% | +5% | -22% |
| 6 hours | 13126 | -34% | -53% | 19% | -21% | -34% |
| 24 hours | 12612 | +211% | -72% | 15% | -12% | +216% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 15 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5162 | -11% | -18% | 29% |
| 1 hour | Not trending | 8129 | -28% | -39% | 23% |
| 1 hour | Graduated | 10349 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2953 | -61% | -100% | 10% |
| 6 hours | Trending | 5096 | -26% | -41% | 21% |
| 6 hours | Not trending | 8021 | -39% | -63% | 18% |
| 6 hours | Graduated | 10194 | -25% | -38% | 23% |
| 6 hours | Still bonding | 2928 | -67% | -100% | 7% |
| 24 hours | Trending | 4873 | -26% | -64% | 17% |
| 24 hours | Not trending | 7730 | +361% | -77% | 13% |
| 24 hours | Graduated | 9787 | -27% | -61% | 17% |
| 24 hours | Still bonding | 2821 | +1038% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4435 | -11% | -17% | 30% |
| 1 hour | Not copycat | 8871 | -27% | -35% | 23% |
| 6 hours | Copycat | 4403 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8723 | -39% | -62% | 18% |
| 24 hours | Copycat | 4315 | -32% | -66% | 13% |
| 24 hours | Not copycat | 8297 | +338% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5782 | -17% | -28% | +275% | -58% | -43% | -77% |
| skip: only … top traders still holding | 4387 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 4049 | -17% | -39% | -35% | -67% | +828% | -81% |
| skip: coin is … min old | 2650 | -4% | -9% | -15% | -23% | -24% | -48% |
| skip: market cap $… outside range | 1298 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 809 | -42% | -100% | -55% | -100% | -25% | -100% |
| skip: no DEX Screener price yet | 575 | - | - | - | - | - | - |
| skip: top traders only bought $… | 497 | -18% | -6% | -22% | -13% | -29% | -38% |
| skip: already holding it | 111 | +6% | -29% | -19% | -57% | +7% | -86% |
| skip: bought it recently | 32 | -3% | -30% | -41% | -56% | -42% | -77% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
