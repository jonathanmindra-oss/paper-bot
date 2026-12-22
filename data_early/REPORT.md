# Paper-trading scoreboard

Updated 2026-12-22 23:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $4.02 (-96.0%) = cash $0.78 + open coins $3.24 (started $100.00)
- Closed trades: 327 | wins 83 | open 2
- Profit: -$95.22 | average win +$3.83 | average loss -$1.69
- Profit without the single best trade: -$107.86
- How trades ended: stop loss 242, take profit 81, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PS2 | 12-22 15:05 | $2.00 | -23% |
| LUG | 12-22 23:00 | $2.00 | -14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 16:15 | GNCE | -$0.97 | stop loss (-48%) |
| 12-22 16:40 | SHIELD | -$1.19 | stop loss (-59%) |
| 12-22 17:15 | USERZERO | +$2.32 | take profit (+120%) |
| 12-22 17:40 | Melvin | +$2.16 | take profit (+112%) |
| 12-22 19:45 | MUNARA | -$0.98 | stop loss (-48%) |
| 12-22 20:05 | Slopcoin | -$1.69 | stop loss (-84%) |
| 12-22 19:55 | botbook | -$0.83 | stop loss (-40%) |
| 12-22 21:10 | 干嘛猫 | -$0.93 | stop loss (-45%) |
| 12-22 20:50 | botbook | -$1.17 | stop loss (-58%) |
| 12-22 22:45 | Anikura | -$0.90 | stop loss (-44%) |

**Alert scorecard** (16846 FOMO alerts logged, 329 bought; 6682 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 15227 | -20% | -28% | 26% | +4% | -21% |
| 6 hours | 14822 | -1% | -53% | 19% | -16% | -0% |
| 24 hours | 14051 | +219% | -72% | 14% | -18% | +225% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5974 | -10% | -18% | 30% |
| 1 hour | Not trending | 9230 | -27% | -39% | 24% |
| 1 hour | Graduated | 11899 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3324 | -57% | -100% | 10% |
| 6 hours | Trending | 5770 | -26% | -41% | 21% |
| 6 hours | Not trending | 9029 | +15% | -62% | 18% |
| 6 hours | Graduated | 11546 | +18% | -38% | 23% |
| 6 hours | Still bonding | 3272 | -66% | -100% | 7% |
| 24 hours | Trending | 5435 | -27% | -64% | 16% |
| 24 hours | Not trending | 8601 | +376% | -78% | 13% |
| 24 hours | Graduated | 10924 | +16% | -61% | 17% |
| 24 hours | Still bonding | 3123 | +930% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4913 | -10% | -18% | 30% |
| 1 hour | Not copycat | 10314 | -25% | -34% | 24% |
| 6 hours | Copycat | 4780 | -25% | -41% | 22% |
| 6 hours | Not copycat | 10042 | +10% | -60% | 18% |
| 24 hours | Copycat | 4597 | -34% | -68% | 12% |
| 24 hours | Not copycat | 9454 | +343% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6682 | -16% | -28% | +240% | -57% | -38% | -76% |
| skip: only … top traders still holding | 4902 | -39% | -61% | -52% | -79% | -54% | -86% |
| skip: top traders already selling | 4784 | -16% | -39% | -35% | -67% | +744% | -82% |
| skip: coin is … min old | 3099 | -3% | -8% | -13% | -23% | -24% | -48% |
| skip: market cap $… outside range | 1450 | -5% | -2% | +337% | -8% | +348% | -25% |
| skip: liquidity only $… | 892 | -42% | -100% | -57% | -100% | -29% | -100% |
| skip: no DEX Screener price yet | 619 | - | - | - | - | - | - |
| skip: top traders only bought $… | 559 | -19% | -6% | -21% | -13% | -31% | -40% |
| skip: already holding it | 134 | -0% | -31% | -26% | -64% | +0% | -85% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 30 | -14% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |
| skip: bet $… is under the $… minimum buy | 2 | -83% | -83% | - | - | - | - |

## Coinbase trend rules

- Not started yet.
