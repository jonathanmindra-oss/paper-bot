# Paper-trading scoreboard

Updated 2026-12-21 13:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $13.11 (-86.9%) = cash $10.29 + open coins $2.82 (started $100.00)
- Closed trades: 290 | wins 75 | open 1
- Profit: -$87.71 | average win +$3.91 | average loss -$1.77
- Profit without the single best trade: -$100.35
- How trades ended: stop loss 213, take profit 73, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ROBODATA | 12-21 13:00 | $2.00 | +42% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-20 22:45 | InkLaunch | +$3.86 | take profit (+199%) |
| 12-21 00:10 | Pumpai | -$1.87 | stop loss (-93%) |
| 12-21 01:30 | OPENFACE | -$1.37 | stop loss (-68%) |
| 12-21 01:49 | PABLITO | -$1.91 | stop loss (-96%) |
| 12-21 03:05 | Orbit | -$1.65 | stop loss (-82%) |
| 12-21 04:29 | bork | -$0.97 | stop loss (-47%) |
| 12-21 06:05 | BETKOIN | -$1.16 | stop loss (-57%) |
| 12-21 07:05 | SIGIL | -$0.88 | stop loss (-43%) |
| 12-21 07:25 | VIBE | -$1.77 | stop loss (-88%) |
| 12-21 07:40 | Timothée | +$2.04 | take profit (+106%) |

**Alert scorecard** (15073 FOMO alerts logged, 291 bought; 5902 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 13628 | -21% | -28% | 25% | +4% | -22% |
| 6 hours | 13485 | -34% | -53% | 19% | -22% | -34% |
| 24 hours | 12932 | +205% | -72% | 15% | -12% | +210% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 15 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5275 | -11% | -18% | 29% |
| 1 hour | Not trending | 8338 | -28% | -39% | 23% |
| 1 hour | Graduated | 10568 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3056 | -60% | -100% | 10% |
| 6 hours | Trending | 5218 | -26% | -41% | 21% |
| 6 hours | Not trending | 8252 | -39% | -63% | 18% |
| 6 hours | Graduated | 10465 | -24% | -38% | 23% |
| 6 hours | Still bonding | 3016 | -67% | -100% | 7% |
| 24 hours | Trending | 4992 | -26% | -64% | 17% |
| 24 hours | Not trending | 7931 | +351% | -77% | 13% |
| 24 hours | Graduated | 10033 | -27% | -61% | 17% |
| 24 hours | Still bonding | 2895 | +1010% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4516 | -11% | -17% | 30% |
| 1 hour | Not copycat | 9112 | -27% | -36% | 23% |
| 6 hours | Copycat | 4444 | -24% | -41% | 22% |
| 6 hours | Not copycat | 9041 | -39% | -61% | 18% |
| 24 hours | Copycat | 4373 | -32% | -66% | 12% |
| 24 hours | Not copycat | 8559 | +326% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5902 | -17% | -28% | +268% | -58% | -44% | -77% |
| skip: only … top traders still holding | 4506 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 4157 | -18% | -40% | -35% | -67% | +813% | -81% |
| skip: coin is … min old | 2719 | -4% | -8% | -13% | -23% | -25% | -47% |
| skip: market cap $… outside range | 1300 | -5% | -2% | -11% | -8% | -16% | -23% |
| skip: liquidity only $… | 827 | -41% | -100% | -56% | -100% | -24% | -100% |
| skip: no DEX Screener price yet | 583 | - | - | - | - | - | - |
| skip: top traders only bought $… | 504 | -19% | -6% | -23% | -13% | -28% | -36% |
| skip: already holding it | 112 | +5% | -29% | -19% | -55% | +7% | -86% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -78% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
