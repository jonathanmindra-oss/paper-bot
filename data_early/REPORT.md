# Paper-trading scoreboard

Updated 2026-12-21 06:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $12.47 (-87.5%) = cash $10.90 + open coins $1.57 (started $100.00)
- Closed trades: 287 | wins 74 | open 1
- Profit: -$87.10 | average win +$3.94 | average loss -$1.78
- Profit without the single best trade: -$99.74
- How trades ended: stop loss 211, take profit 72, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SIGIL | 12-21 06:25 | $2.00 | -21% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-20 18:50 | RUNES | +$2.21 | take profit (+115%) |
| 12-20 21:25 | BITCOIN | -$0.89 | stop loss (-43%) |
| 12-20 21:35 | Hoppy | +$2.27 | take profit (+118%) |
| 12-20 22:45 | InkLaunch | +$3.86 | take profit (+199%) |
| 12-21 00:10 | Pumpai | -$1.87 | stop loss (-93%) |
| 12-21 01:30 | OPENFACE | -$1.37 | stop loss (-68%) |
| 12-21 01:49 | PABLITO | -$1.91 | stop loss (-96%) |
| 12-21 03:05 | Orbit | -$1.65 | stop loss (-82%) |
| 12-21 04:29 | bork | -$0.97 | stop loss (-47%) |
| 12-21 06:05 | BETKOIN | -$1.16 | stop loss (-57%) |

**Alert scorecard** (14888 FOMO alerts logged, 288 bought; 5848 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 13434 | -22% | -28% | 25% | +4% | -22% |
| 6 hours | 13278 | -34% | -53% | 19% | -21% | -34% |
| 24 hours | 12760 | +208% | -72% | 15% | -12% | +213% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 15 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5201 | -11% | -18% | 29% |
| 1 hour | Not trending | 8218 | -28% | -39% | 23% |
| 1 hour | Graduated | 10442 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2988 | -61% | -100% | 10% |
| 6 hours | Trending | 5152 | -26% | -41% | 21% |
| 6 hours | Not trending | 8111 | -39% | -62% | 18% |
| 6 hours | Graduated | 10323 | -24% | -38% | 23% |
| 6 hours | Still bonding | 2951 | -67% | -100% | 7% |
| 24 hours | Trending | 4934 | -26% | -64% | 17% |
| 24 hours | Not trending | 7817 | +357% | -77% | 13% |
| 24 hours | Graduated | 9908 | -27% | -61% | 17% |
| 24 hours | Still bonding | 2848 | +1028% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4438 | -11% | -17% | 30% |
| 1 hour | Not copycat | 8996 | -27% | -35% | 23% |
| 6 hours | Copycat | 4433 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8845 | -39% | -61% | 18% |
| 24 hours | Copycat | 4341 | -32% | -66% | 13% |
| 24 hours | Not copycat | 8419 | +332% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5848 | -17% | -28% | +274% | -58% | -43% | -77% |
| skip: only … top traders still holding | 4445 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 4096 | -18% | -39% | -35% | -67% | +819% | -81% |
| skip: coin is … min old | 2674 | -4% | -8% | -13% | -23% | -24% | -47% |
| skip: market cap $… outside range | 1299 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 818 | -43% | -100% | -56% | -100% | -25% | -100% |
| skip: no DEX Screener price yet | 581 | - | - | - | - | - | - |
| skip: top traders only bought $… | 501 | -19% | -6% | -22% | -12% | -29% | -38% |
| skip: already holding it | 112 | +5% | -31% | -18% | -55% | +7% | -86% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -42% | -77% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
