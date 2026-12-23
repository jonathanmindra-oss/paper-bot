# Paper-trading scoreboard

Updated 2026-12-23 06:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $3.33 (-96.7%) = cash $1.80 + open coins $1.53 (started $100.00)
- Closed trades: 328 | wins 83 | open 1
- Profit: -$96.20 | average win +$3.83 | average loss -$1.69
- Profit without the single best trade: -$108.84
- How trades ended: stop loss 243, take profit 81, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PS2 | 12-22 15:05 | $2.00 | -23% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 16:40 | SHIELD | -$1.19 | stop loss (-59%) |
| 12-22 17:15 | USERZERO | +$2.32 | take profit (+120%) |
| 12-22 17:40 | Melvin | +$2.16 | take profit (+112%) |
| 12-22 19:45 | MUNARA | -$0.98 | stop loss (-48%) |
| 12-22 20:05 | Slopcoin | -$1.69 | stop loss (-84%) |
| 12-22 19:55 | botbook | -$0.83 | stop loss (-40%) |
| 12-22 21:10 | 干嘛猫 | -$0.93 | stop loss (-45%) |
| 12-22 20:50 | botbook | -$1.17 | stop loss (-58%) |
| 12-22 22:45 | Anikura | -$0.90 | stop loss (-44%) |
| 12-22 23:30 | LUG | -$0.98 | stop loss (-48%) |

**Alert scorecard** (17259 FOMO alerts logged, 329 bought; 6792 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 15656 | -20% | -28% | 26% | +3% | -21% |
| 6 hours | 15411 | -2% | -53% | 19% | -17% | -2% |
| 24 hours | 14401 | +213% | -72% | 15% | -15% | +218% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 6173 | -10% | -18% | 29% |
| 1 hour | Not trending | 9460 | -27% | -38% | 24% |
| 1 hour | Graduated | 12275 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3377 | -58% | -100% | 10% |
| 6 hours | Trending | 6055 | -27% | -42% | 21% |
| 6 hours | Not trending | 9333 | +13% | -61% | 18% |
| 6 hours | Graduated | 12061 | +15% | -38% | 22% |
| 6 hours | Still bonding | 3346 | -67% | -100% | 8% |
| 24 hours | Trending | 5571 | -27% | -64% | 16% |
| 24 hours | Not trending | 8807 | +366% | -77% | 13% |
| 24 hours | Graduated | 11208 | +15% | -61% | 17% |
| 24 hours | Still bonding | 3189 | +909% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 5069 | -11% | -18% | 30% |
| 1 hour | Not copycat | 10587 | -25% | -34% | 24% |
| 6 hours | Copycat | 4989 | -25% | -42% | 22% |
| 6 hours | Not copycat | 10422 | +8% | -60% | 18% |
| 24 hours | Copycat | 4662 | -34% | -68% | 12% |
| 24 hours | Not copycat | 9739 | +332% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6792 | -16% | -27% | +233% | -57% | -38% | -76% |
| skip: only … top traders still holding | 4991 | -39% | -60% | -52% | -78% | -54% | -86% |
| skip: top traders already selling | 4945 | -16% | -40% | -36% | -67% | +720% | -81% |
| skip: coin is … min old | 3182 | -4% | -8% | -13% | -23% | -24% | -47% |
| skip: market cap $… outside range | 1467 | -5% | -2% | +322% | -9% | +340% | -24% |
| skip: liquidity only $… | 910 | -43% | -100% | -58% | -100% | -30% | -100% |
| skip: no DEX Screener price yet | 635 | - | - | - | - | - | - |
| skip: top traders only bought $… | 569 | -19% | -7% | -22% | -14% | -30% | -39% |
| skip: already holding it | 134 | -1% | -31% | -27% | -65% | -1% | -85% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 30 | -16% | -37% | -68% | -75% | -84% | -92% |
| skip: bet $… is under the $… minimum buy | 19 | -43% | -56% | -82% | -91% | - | - |
| skip: big-name copycat (…) | 10 | -50% | -69% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
