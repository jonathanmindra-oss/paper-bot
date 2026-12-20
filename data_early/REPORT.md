# Paper-trading scoreboard

Updated 2026-12-20 11:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $6.05 (-94.0%) = cash $6.05 + open coins $0.00 (started $100.00)
- Closed trades: 274 | wins 70 | open 0
- Profit: -$93.95 | average win +$3.89 | average loss -$1.80
- Profit without the single best trade: -$106.59
- How trades ended: stop loss 202, take profit 68, time limit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-20 01:05 | Jade | -$1.33 | stop loss (-66%) |
| 12-20 01:10 | clavcoin | -$1.94 | stop loss (-97%) |
| 12-20 01:55 | Imagine | -$1.23 | stop loss (-61%) |
| 12-20 02:20 | DECLAUDE | -$0.93 | stop loss (-45%) |
| 12-20 02:30 | NIKUMARU | +$2.14 | take profit (+111%) |
| 12-20 05:00 | TPB | -$0.87 | stop loss (-42%) |
| 12-20 07:40 | RENTR | +$3.24 | take profit (+167%) |
| 12-20 09:00 | MULLIGAN | -$1.63 | stop loss (-81%) |
| 12-20 09:20 | coin | -$1.67 | stop loss (-83%) |
| 12-20 11:25 | 総 | +$2.55 | take profit (+132%) |

**Alert scorecard** (14234 FOMO alerts logged, 274 bought; 5528 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12890 | -21% | -28% | 25% | +6% | -22% |
| 6 hours | 12714 | -34% | -54% | 19% | -22% | -34% |
| 24 hours | 12130 | +219% | -72% | 14% | -18% | +224% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4982 | -12% | -18% | 29% |
| 1 hour | Not trending | 7899 | -28% | -39% | 23% |
| 1 hour | Graduated | 10005 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2881 | -61% | -100% | 10% |
| 6 hours | Trending | 4912 | -26% | -42% | 21% |
| 6 hours | Not trending | 7793 | -39% | -63% | 18% |
| 6 hours | Graduated | 9864 | -25% | -38% | 23% |
| 6 hours | Still bonding | 2846 | -66% | -100% | 7% |
| 24 hours | Trending | 4675 | -31% | -65% | 16% |
| 24 hours | Not trending | 7446 | +377% | -78% | 13% |
| 24 hours | Graduated | 9406 | -29% | -61% | 17% |
| 24 hours | Still bonding | 2720 | +1079% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4359 | -11% | -17% | 30% |
| 1 hour | Not copycat | 8531 | -27% | -36% | 23% |
| 6 hours | Copycat | 4336 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8378 | -39% | -63% | 18% |
| 24 hours | Copycat | 4193 | -32% | -67% | 12% |
| 24 hours | Not copycat | 7937 | +352% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5528 | -18% | -28% | +287% | -59% | -44% | -78% |
| skip: only … top traders still holding | 4241 | -41% | -63% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 3926 | -18% | -39% | -35% | -67% | +856% | -82% |
| skip: coin is … min old | 2539 | -4% | -9% | -14% | -23% | -26% | -48% |
| skip: market cap $… outside range | 1279 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 780 | -41% | -100% | -56% | -100% | -22% | -100% |
| skip: no DEX Screener price yet | 553 | - | - | - | - | - | - |
| skip: top traders only bought $… | 464 | -18% | -6% | -22% | -12% | -28% | -37% |
| skip: already holding it | 106 | +4% | -31% | -20% | -59% | -21% | -87% |
| skip: bought it recently | 30 | -5% | -37% | -41% | -58% | -44% | -82% |
| skip: already up …% since the alert | 28 | -16% | -37% | -70% | -77% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
