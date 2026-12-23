# Paper-trading scoreboard

Updated 2026-12-23 22:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $8.77 (-91.2%) = cash $6.80 + open coins $1.97 (started $100.00)
- Closed trades: 331 | wins 85 | open 1
- Profit: -$91.20 | average win +$3.81 | average loss -$1.69
- Profit without the single best trade: -$103.84
- How trades ended: stop loss 244, take profit 83, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| KoBpfB6P | 12-23 22:40 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 17:40 | Melvin | +$2.16 | take profit (+112%) |
| 12-22 19:45 | MUNARA | -$0.98 | stop loss (-48%) |
| 12-22 20:05 | Slopcoin | -$1.69 | stop loss (-84%) |
| 12-22 19:55 | botbook | -$0.83 | stop loss (-40%) |
| 12-22 21:10 | 干嘛猫 | -$0.93 | stop loss (-45%) |
| 12-22 20:50 | botbook | -$1.17 | stop loss (-58%) |
| 12-22 22:45 | Anikura | -$0.90 | stop loss (-44%) |
| 12-22 23:30 | LUG | -$0.98 | stop loss (-48%) |
| 12-23 18:50 | Harvo | +$2.87 | take profit (+149%) |
| 12-23 19:15 | boids | +$3.00 | take profit (+155%) |

**Alert scorecard** (17870 FOMO alerts logged, 332 bought; 7154 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 16187 | -21% | -28% | 26% | +4% | -21% |
| 6 hours | 15973 | -4% | -54% | 19% | -17% | -4% |
| 24 hours | 15261 | +199% | -72% | 15% | -19% | +204% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 6395 | -11% | -18% | 29% |
| 1 hour | Not trending | 9769 | -27% | -39% | 24% |
| 1 hour | Graduated | 12691 | -10% | -17% | 30% |
| 1 hour | Still bonding | 3492 | -58% | -100% | 10% |
| 6 hours | Trending | 6307 | -28% | -43% | 20% |
| 6 hours | Not trending | 9643 | +11% | -62% | 18% |
| 6 hours | Graduated | 12516 | +13% | -39% | 22% |
| 6 hours | Still bonding | 3453 | -67% | -100% | 8% |
| 24 hours | Trending | 5986 | -28% | -65% | 17% |
| 24 hours | Not trending | 9252 | +347% | -77% | 13% |
| 24 hours | Graduated | 11927 | +13% | -61% | 17% |
| 24 hours | Still bonding | 3330 | +867% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 5194 | -11% | -18% | 30% |
| 1 hour | Not copycat | 10993 | -25% | -34% | 24% |
| 6 hours | Copycat | 5138 | -25% | -42% | 22% |
| 6 hours | Not copycat | 10835 | +6% | -60% | 17% |
| 24 hours | Copycat | 4926 | -32% | -68% | 12% |
| 24 hours | Not copycat | 10335 | +309% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 7154 | -17% | -28% | +223% | -57% | -35% | -76% |
| skip: top traders already selling | 5179 | -17% | -40% | -38% | -69% | +660% | -81% |
| skip: only … top traders still holding | 5145 | -39% | -59% | -52% | -78% | -53% | -85% |
| skip: coin is … min old | 3266 | -4% | -8% | -13% | -23% | -25% | -47% |
| skip: market cap $… outside range | 1496 | -5% | -2% | +317% | -9% | +321% | -24% |
| skip: liquidity only $… | 964 | -45% | -100% | -59% | -100% | -32% | -100% |
| skip: no DEX Screener price yet | 662 | - | - | - | - | - | - |
| skip: top traders only bought $… | 590 | -20% | -7% | -22% | -15% | -31% | -40% |
| skip: already holding it | 134 | -1% | -31% | -27% | -65% | -9% | -87% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 30 | -16% | -37% | -68% | -75% | -84% | -91% |
| skip: bet $… is under the $… minimum buy | 23 | -37% | -46% | -57% | -82% | -92% | -92% |
| skip: big-name copycat (…) | 10 | -50% | -69% | -91% | -92% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
