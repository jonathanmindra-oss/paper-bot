# Paper-trading scoreboard

Updated 2026-12-20 16:25 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $5.09 (-94.9%) = cash $2.43 + open coins $2.66 (started $100.00)
- Closed trades: 275 | wins 70 | open 1
- Profit: -$95.57 | average win +$3.89 | average loss -$1.79
- Profit without the single best trade: -$108.21
- How trades ended: stop loss 203, take profit 68, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| NISEAI | 12-20 15:05 | $2.00 | +34% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-20 01:10 | clavcoin | -$1.94 | stop loss (-97%) |
| 12-20 01:55 | Imagine | -$1.23 | stop loss (-61%) |
| 12-20 02:20 | DECLAUDE | -$0.93 | stop loss (-45%) |
| 12-20 02:30 | NIKUMARU | +$2.14 | take profit (+111%) |
| 12-20 05:00 | TPB | -$0.87 | stop loss (-42%) |
| 12-20 07:40 | RENTR | +$3.24 | take profit (+167%) |
| 12-20 09:00 | MULLIGAN | -$1.63 | stop loss (-81%) |
| 12-20 09:20 | coin | -$1.67 | stop loss (-83%) |
| 12-20 11:25 | 総 | +$2.55 | take profit (+132%) |
| 12-20 13:10 | DOR | -$1.62 | stop loss (-81%) |

**Alert scorecard** (14329 FOMO alerts logged, 276 bought; 5595 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12971 | -21% | -28% | 25% | +6% | -22% |
| 6 hours | 12885 | -34% | -54% | 19% | -22% | -34% |
| 24 hours | 12207 | +218% | -72% | 14% | -19% | +223% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5016 | -12% | -18% | 29% |
| 1 hour | Not trending | 7946 | -28% | -39% | 23% |
| 1 hour | Graduated | 10062 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2905 | -61% | -100% | 10% |
| 6 hours | Trending | 4980 | -26% | -42% | 21% |
| 6 hours | Not trending | 7896 | -39% | -63% | 18% |
| 6 hours | Graduated | 10000 | -25% | -38% | 23% |
| 6 hours | Still bonding | 2881 | -66% | -100% | 7% |
| 24 hours | Trending | 4701 | -30% | -65% | 16% |
| 24 hours | Not trending | 7497 | +374% | -78% | 13% |
| 24 hours | Graduated | 9469 | -29% | -61% | 17% |
| 24 hours | Still bonding | 2734 | +1073% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4375 | -11% | -17% | 30% |
| 1 hour | Not copycat | 8596 | -27% | -36% | 23% |
| 6 hours | Copycat | 4357 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8528 | -39% | -62% | 18% |
| 24 hours | Copycat | 4219 | -32% | -66% | 12% |
| 24 hours | Not copycat | 7988 | +350% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5595 | -18% | -28% | +284% | -59% | -44% | -78% |
| skip: only … top traders still holding | 4272 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 3944 | -18% | -39% | -35% | -67% | +852% | -82% |
| skip: coin is … min old | 2554 | -4% | -9% | -14% | -23% | -26% | -48% |
| skip: market cap $… outside range | 1286 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 794 | -42% | -100% | -54% | -100% | -22% | -100% |
| skip: no DEX Screener price yet | 557 | - | - | - | - | - | - |
| skip: top traders only bought $… | 468 | -17% | -6% | -22% | -13% | -28% | -36% |
| skip: already holding it | 106 | +4% | -31% | -20% | -59% | -23% | -87% |
| skip: bought it recently | 30 | -5% | -37% | -41% | -56% | -44% | -82% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
