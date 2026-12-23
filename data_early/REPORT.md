# Paper-trading scoreboard

Updated 2026-12-23 19:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $5.77 (-94.2%) = cash $3.80 + open coins $1.97 (started $100.00)
- Closed trades: 330 | wins 84 | open 1
- Profit: -$94.20 | average win +$3.82 | average loss -$1.69
- Profit without the single best trade: -$106.84
- How trades ended: stop loss 244, take profit 82, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| boids | 12-23 19:10 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 17:15 | USERZERO | +$2.32 | take profit (+120%) |
| 12-22 17:40 | Melvin | +$2.16 | take profit (+112%) |
| 12-22 19:45 | MUNARA | -$0.98 | stop loss (-48%) |
| 12-22 20:05 | Slopcoin | -$1.69 | stop loss (-84%) |
| 12-22 19:55 | botbook | -$0.83 | stop loss (-40%) |
| 12-22 21:10 | 干嘛猫 | -$0.93 | stop loss (-45%) |
| 12-22 20:50 | botbook | -$1.17 | stop loss (-58%) |
| 12-22 22:45 | Anikura | -$0.90 | stop loss (-44%) |
| 12-22 23:30 | LUG | -$0.98 | stop loss (-48%) |
| 12-23 18:50 | Harvo | +$2.87 | take profit (+149%) |

**Alert scorecard** (17702 FOMO alerts logged, 331 bought; 7026 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 16039 | -21% | -28% | 26% | +3% | -21% |
| 6 hours | 15874 | -4% | -54% | 19% | -17% | -4% |
| 24 hours | 14918 | +205% | -72% | 15% | -18% | +210% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 6341 | -11% | -18% | 29% |
| 1 hour | Not trending | 9675 | -27% | -39% | 24% |
| 1 hour | Graduated | 12573 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3462 | -58% | -100% | 10% |
| 6 hours | Trending | 6254 | -28% | -43% | 20% |
| 6 hours | Not trending | 9597 | +12% | -62% | 18% |
| 6 hours | Graduated | 12440 | +14% | -39% | 22% |
| 6 hours | Still bonding | 3430 | -67% | -100% | 7% |
| 24 hours | Trending | 5816 | -27% | -64% | 17% |
| 24 hours | Not trending | 9079 | +355% | -77% | 13% |
| 24 hours | Graduated | 11635 | +14% | -61% | 17% |
| 24 hours | Still bonding | 3279 | +882% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 5151 | -11% | -18% | 30% |
| 1 hour | Not copycat | 10888 | -25% | -34% | 24% |
| 6 hours | Copycat | 5117 | -25% | -42% | 22% |
| 6 hours | Not copycat | 10757 | +6% | -60% | 18% |
| 24 hours | Copycat | 4790 | -31% | -68% | 12% |
| 24 hours | Not copycat | 10128 | +317% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 7026 | -16% | -27% | +226% | -57% | -35% | -76% |
| skip: top traders already selling | 5111 | -17% | -40% | -37% | -68% | +689% | -81% |
| skip: only … top traders still holding | 5102 | -38% | -59% | -52% | -78% | -53% | -86% |
| skip: coin is … min old | 3245 | -4% | -8% | -13% | -23% | -24% | -47% |
| skip: market cap $… outside range | 1483 | -6% | -2% | +318% | -9% | +332% | -24% |
| skip: liquidity only $… | 946 | -44% | -100% | -59% | -100% | -31% | -100% |
| skip: no DEX Screener price yet | 661 | - | - | - | - | - | - |
| skip: top traders only bought $… | 588 | -20% | -7% | -22% | -15% | -31% | -40% |
| skip: already holding it | 134 | -1% | -31% | -27% | -65% | -9% | -87% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 30 | -16% | -37% | -68% | -75% | -84% | -91% |
| skip: bet $… is under the $… minimum buy | 23 | -37% | -46% | -54% | -81% | - | - |
| skip: big-name copycat (…) | 10 | -50% | -69% | -91% | -92% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
