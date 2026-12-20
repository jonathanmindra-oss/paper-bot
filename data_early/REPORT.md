# Paper-trading scoreboard

Updated 2026-12-20 09:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $2.89 (-97.1%) = cash $1.50 + open coins $1.39 (started $100.00)
- Closed trades: 273 | wins 69 | open 1
- Profit: -$96.50 | average win +$3.91 | average loss -$1.80
- Profit without the single best trade: -$109.14
- How trades ended: stop loss 202, take profit 67, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 総 | 12-20 09:35 | $2.00 | -30% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-20 00:50 | ataky | -$1.56 | stop loss (-78%) |
| 12-20 01:05 | Jade | -$1.33 | stop loss (-66%) |
| 12-20 01:10 | clavcoin | -$1.94 | stop loss (-97%) |
| 12-20 01:55 | Imagine | -$1.23 | stop loss (-61%) |
| 12-20 02:20 | DECLAUDE | -$0.93 | stop loss (-45%) |
| 12-20 02:30 | NIKUMARU | +$2.14 | take profit (+111%) |
| 12-20 05:00 | TPB | -$0.87 | stop loss (-42%) |
| 12-20 07:40 | RENTR | +$3.24 | take profit (+167%) |
| 12-20 09:00 | MULLIGAN | -$1.63 | stop loss (-81%) |
| 12-20 09:20 | coin | -$1.67 | stop loss (-83%) |

**Alert scorecard** (14190 FOMO alerts logged, 274 bought; 5504 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12829 | -21% | -28% | 25% | +6% | -22% |
| 6 hours | 12655 | -34% | -54% | 19% | -22% | -34% |
| 24 hours | 12096 | +220% | -72% | 14% | -18% | +225% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4955 | -12% | -18% | 29% |
| 1 hour | Not trending | 7865 | -28% | -39% | 23% |
| 1 hour | Graduated | 9961 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2864 | -60% | -100% | 10% |
| 6 hours | Trending | 4890 | -27% | -42% | 21% |
| 6 hours | Not trending | 7756 | -39% | -63% | 18% |
| 6 hours | Graduated | 9822 | -25% | -38% | 23% |
| 6 hours | Still bonding | 2829 | -67% | -100% | 7% |
| 24 hours | Trending | 4664 | -31% | -65% | 16% |
| 24 hours | Not trending | 7423 | +378% | -78% | 13% |
| 24 hours | Graduated | 9389 | -29% | -61% | 17% |
| 24 hours | Still bonding | 2703 | +1086% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4349 | -11% | -17% | 30% |
| 1 hour | Not copycat | 8480 | -27% | -36% | 23% |
| 6 hours | Copycat | 4328 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8327 | -40% | -63% | 18% |
| 24 hours | Copycat | 4184 | -32% | -67% | 12% |
| 24 hours | Not copycat | 7912 | +353% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5504 | -18% | -28% | +289% | -59% | -44% | -78% |
| skip: only … top traders still holding | 4228 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 3915 | -18% | -39% | -35% | -67% | +857% | -82% |
| skip: coin is … min old | 2527 | -4% | -9% | -15% | -23% | -26% | -48% |
| skip: market cap $… outside range | 1276 | -5% | -2% | -11% | -8% | -15% | -22% |
| skip: liquidity only $… | 777 | -41% | -100% | -56% | -100% | -22% | -100% |
| skip: no DEX Screener price yet | 553 | - | - | - | - | - | - |
| skip: top traders only bought $… | 462 | -18% | -6% | -22% | -13% | -28% | -37% |
| skip: already holding it | 106 | +4% | -31% | -20% | -59% | -21% | -87% |
| skip: bought it recently | 30 | -5% | -37% | -41% | -58% | -44% | -82% |
| skip: already up …% since the alert | 28 | -16% | -37% | -70% | -77% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
