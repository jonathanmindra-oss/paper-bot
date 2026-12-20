# Paper-trading scoreboard

Updated 2026-12-20 19:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $16.59 (-83.4%) = cash $16.59 + open coins $0.00 (started $100.00)
- Closed trades: 278 | wins 72 | open 0
- Profit: -$83.41 | average win +$3.96 | average loss -$1.79
- Profit without the single best trade: -$96.05
- How trades ended: stop loss 204, take profit 70, time limit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-20 02:30 | NIKUMARU | +$2.14 | take profit (+111%) |
| 12-20 05:00 | TPB | -$0.87 | stop loss (-42%) |
| 12-20 07:40 | RENTR | +$3.24 | take profit (+167%) |
| 12-20 09:00 | MULLIGAN | -$1.63 | stop loss (-81%) |
| 12-20 09:20 | coin | -$1.67 | stop loss (-83%) |
| 12-20 11:25 | 総 | +$2.55 | take profit (+132%) |
| 12-20 13:10 | DOR | -$1.62 | stop loss (-81%) |
| 12-20 16:30 | NISEAI | +$10.83 | take profit (+555%) |
| 12-20 18:00 | R3D | -$0.88 | stop loss (-43%) |
| 12-20 18:50 | RUNES | +$2.21 | take profit (+115%) |

**Alert scorecard** (14444 FOMO alerts logged, 278 bought; 5653 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 13080 | -21% | -28% | 25% | +6% | -22% |
| 6 hours | 12946 | -34% | -54% | 19% | -22% | -34% |
| 24 hours | 12358 | +216% | -72% | 15% | -10% | +221% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5068 | -11% | -18% | 29% |
| 1 hour | Not trending | 8003 | -28% | -39% | 23% |
| 1 hour | Graduated | 10153 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2923 | -60% | -100% | 10% |
| 6 hours | Trending | 5000 | -26% | -41% | 21% |
| 6 hours | Not trending | 7937 | -39% | -63% | 18% |
| 6 hours | Graduated | 10041 | -25% | -38% | 23% |
| 6 hours | Still bonding | 2901 | -66% | -100% | 7% |
| 24 hours | Trending | 4786 | -26% | -64% | 17% |
| 24 hours | Not trending | 7563 | +370% | -78% | 13% |
| 24 hours | Graduated | 9593 | -27% | -61% | 17% |
| 24 hours | Still bonding | 2761 | +1062% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4387 | -11% | -17% | 30% |
| 1 hour | Not copycat | 8693 | -27% | -36% | 23% |
| 6 hours | Copycat | 4374 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8572 | -39% | -62% | 18% |
| 24 hours | Copycat | 4255 | -31% | -66% | 13% |
| 24 hours | Not copycat | 8103 | +346% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5653 | -18% | -28% | +281% | -59% | -43% | -78% |
| skip: only … top traders still holding | 4310 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 3964 | -18% | -39% | -35% | -67% | +839% | -81% |
| skip: coin is … min old | 2586 | -4% | -9% | -14% | -23% | -25% | -48% |
| skip: market cap $… outside range | 1290 | -5% | -2% | -11% | -8% | -15% | -22% |
| skip: liquidity only $… | 797 | -42% | -100% | -55% | -100% | -22% | -100% |
| skip: no DEX Screener price yet | 562 | - | - | - | - | - | - |
| skip: top traders only bought $… | 477 | -18% | -6% | -22% | -12% | -28% | -37% |
| skip: already holding it | 108 | +6% | -31% | -20% | -59% | +7% | -86% |
| skip: bought it recently | 30 | -5% | -37% | -41% | -56% | -44% | -82% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
