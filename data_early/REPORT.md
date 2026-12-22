# Paper-trading scoreboard

Updated 2026-12-22 20:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $5.54 (-94.5%) = cash $2.61 + open coins $2.93 (started $100.00)
- Closed trades: 325 | wins 83 | open 2
- Profit: -$93.39 | average win +$3.83 | average loss -$1.70
- Profit without the single best trade: -$106.03
- How trades ended: stop loss 240, take profit 81, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PS2 | 12-22 15:05 | $2.00 | -23% |
| 干嘛猫 | 12-22 20:25 | $2.00 | -29% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 15:05 | PI | -$1.64 | stop loss (-82%) |
| 12-22 16:05 | RATS | -$1.21 | stop loss (-60%) |
| 12-22 16:15 | GNCE | -$0.97 | stop loss (-48%) |
| 12-22 16:40 | SHIELD | -$1.19 | stop loss (-59%) |
| 12-22 17:15 | USERZERO | +$2.32 | take profit (+120%) |
| 12-22 17:40 | Melvin | +$2.16 | take profit (+112%) |
| 12-22 19:45 | MUNARA | -$0.98 | stop loss (-48%) |
| 12-22 20:05 | Slopcoin | -$1.69 | stop loss (-84%) |
| 12-22 19:55 | botbook | -$0.83 | stop loss (-40%) |
| 12-22 20:50 | botbook | -$1.17 | stop loss (-58%) |

**Alert scorecard** (16596 FOMO alerts logged, 327 bought; 6622 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 14983 | -20% | -28% | 26% | +4% | -21% |
| 6 hours | 14695 | -0% | -53% | 19% | -15% | -0% |
| 24 hours | 13930 | +222% | -72% | 14% | -17% | +227% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5842 | -11% | -18% | 29% |
| 1 hour | Not trending | 9118 | -27% | -39% | 24% |
| 1 hour | Graduated | 11690 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3289 | -58% | -100% | 10% |
| 6 hours | Trending | 5707 | -25% | -41% | 21% |
| 6 hours | Not trending | 8965 | +16% | -62% | 18% |
| 6 hours | Graduated | 11436 | +18% | -38% | 23% |
| 6 hours | Still bonding | 3255 | -66% | -100% | 8% |
| 24 hours | Trending | 5394 | -27% | -64% | 16% |
| 24 hours | Not trending | 8521 | +380% | -78% | 13% |
| 24 hours | Graduated | 10810 | +17% | -61% | 17% |
| 24 hours | Still bonding | 3116 | +932% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4811 | -11% | -17% | 30% |
| 1 hour | Not copycat | 10172 | -25% | -34% | 24% |
| 6 hours | Copycat | 4750 | -24% | -41% | 22% |
| 6 hours | Not copycat | 9945 | +11% | -60% | 18% |
| 24 hours | Copycat | 4564 | -34% | -68% | 12% |
| 24 hours | Not copycat | 9366 | +346% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6622 | -16% | -28% | +243% | -58% | -37% | -76% |
| skip: only … top traders still holding | 4839 | -39% | -61% | -52% | -79% | -54% | -86% |
| skip: top traders already selling | 4692 | -16% | -39% | -35% | -67% | +754% | -82% |
| skip: coin is … min old | 3053 | -3% | -8% | -12% | -22% | -24% | -48% |
| skip: market cap $… outside range | 1420 | -6% | -2% | +339% | -8% | +351% | -25% |
| skip: liquidity only $… | 888 | -42% | -100% | -57% | -100% | -29% | -100% |
| skip: no DEX Screener price yet | 615 | - | - | - | - | - | - |
| skip: top traders only bought $… | 554 | -19% | -6% | -21% | -13% | -31% | -39% |
| skip: already holding it | 133 | -0% | -31% | -24% | -60% | +0% | -85% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 29 | -14% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
