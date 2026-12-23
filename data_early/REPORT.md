# Paper-trading scoreboard

Updated 2026-12-23 16:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $3.16 (-96.8%) = cash $1.80 + open coins $1.36 (started $100.00)
- Closed trades: 328 | wins 83 | open 1
- Profit: -$96.20 | average win +$3.83 | average loss -$1.69
- Profit without the single best trade: -$108.84
- How trades ended: stop loss 243, take profit 81, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PS2 | 12-22 15:05 | $2.00 | -32% |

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

**Alert scorecard** (17582 FOMO alerts logged, 329 bought; 6967 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 15935 | -20% | -28% | 26% | +3% | -21% |
| 6 hours | 15835 | -4% | -54% | 19% | -17% | -3% |
| 24 hours | 14791 | +207% | -72% | 15% | -17% | +212% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 6287 | -11% | -18% | 29% |
| 1 hour | Not trending | 9625 | -27% | -39% | 24% |
| 1 hour | Graduated | 12487 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3444 | -58% | -100% | 10% |
| 6 hours | Trending | 6237 | -28% | -43% | 20% |
| 6 hours | Not trending | 9575 | +12% | -62% | 18% |
| 6 hours | Graduated | 12407 | +14% | -39% | 22% |
| 6 hours | Still bonding | 3424 | -67% | -100% | 7% |
| 24 hours | Trending | 5759 | -27% | -64% | 17% |
| 24 hours | Not trending | 9009 | +357% | -77% | 13% |
| 24 hours | Graduated | 11521 | +15% | -60% | 17% |
| 24 hours | Still bonding | 3266 | +886% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 5132 | -11% | -18% | 30% |
| 1 hour | Not copycat | 10803 | -25% | -34% | 24% |
| 6 hours | Copycat | 5108 | -25% | -42% | 22% |
| 6 hours | Not copycat | 10727 | +6% | -60% | 18% |
| 24 hours | Copycat | 4776 | -32% | -68% | 12% |
| 24 hours | Not copycat | 10015 | +321% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6967 | -16% | -27% | +227% | -57% | -37% | -76% |
| skip: top traders already selling | 5075 | -17% | -40% | -37% | -68% | +699% | -81% |
| skip: only … top traders still holding | 5067 | -38% | -59% | -52% | -78% | -53% | -86% |
| skip: coin is … min old | 3226 | -4% | -8% | -13% | -23% | -24% | -47% |
| skip: market cap $… outside range | 1478 | -5% | -2% | +319% | -9% | +334% | -24% |
| skip: liquidity only $… | 933 | -44% | -100% | -58% | -100% | -31% | -100% |
| skip: no DEX Screener price yet | 654 | - | - | - | - | - | - |
| skip: top traders only bought $… | 585 | -20% | -7% | -22% | -15% | -31% | -40% |
| skip: already holding it | 134 | -1% | -31% | -27% | -65% | -8% | -86% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 30 | -16% | -37% | -68% | -75% | -84% | -92% |
| skip: bet $… is under the $… minimum buy | 23 | -37% | -46% | -54% | -81% | - | - |
| skip: big-name copycat (…) | 10 | -50% | -69% | -91% | -92% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
