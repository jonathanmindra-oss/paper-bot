# Paper-trading scoreboard

Updated 2026-12-20 17:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $16.45 (-83.5%) = cash $11.26 + open coins $5.19 (started $100.00)
- Closed trades: 276 | wins 71 | open 2
- Profit: -$84.74 | average win +$3.99 | average loss -$1.79
- Profit without the single best trade: -$97.38
- How trades ended: stop loss 203, take profit 69, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| R3D | 12-20 16:30 | $2.00 | +74% |
| RUNES | 12-20 17:25 | $2.00 | -13% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-20 01:55 | Imagine | -$1.23 | stop loss (-61%) |
| 12-20 02:20 | DECLAUDE | -$0.93 | stop loss (-45%) |
| 12-20 02:30 | NIKUMARU | +$2.14 | take profit (+111%) |
| 12-20 05:00 | TPB | -$0.87 | stop loss (-42%) |
| 12-20 07:40 | RENTR | +$3.24 | take profit (+167%) |
| 12-20 09:00 | MULLIGAN | -$1.63 | stop loss (-81%) |
| 12-20 09:20 | coin | -$1.67 | stop loss (-83%) |
| 12-20 11:25 | 総 | +$2.55 | take profit (+132%) |
| 12-20 13:10 | DOR | -$1.62 | stop loss (-81%) |
| 12-20 16:30 | NISEAI | +$10.83 | take profit (+555%) |

**Alert scorecard** (14374 FOMO alerts logged, 278 bought; 5614 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12995 | -21% | -28% | 25% | +6% | -22% |
| 6 hours | 12906 | -34% | -54% | 19% | -22% | -34% |
| 24 hours | 12235 | +217% | -72% | 14% | -19% | +222% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5030 | -12% | -18% | 29% |
| 1 hour | Not trending | 7956 | -28% | -39% | 23% |
| 1 hour | Graduated | 10081 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2910 | -60% | -100% | 10% |
| 6 hours | Trending | 4988 | -26% | -41% | 21% |
| 6 hours | Not trending | 7909 | -39% | -62% | 18% |
| 6 hours | Graduated | 10018 | -25% | -38% | 23% |
| 6 hours | Still bonding | 2884 | -66% | -100% | 7% |
| 24 hours | Trending | 4721 | -30% | -65% | 16% |
| 24 hours | Not trending | 7505 | +373% | -78% | 13% |
| 24 hours | Graduated | 9488 | -29% | -61% | 17% |
| 24 hours | Still bonding | 2743 | +1069% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4376 | -11% | -17% | 30% |
| 1 hour | Not copycat | 8619 | -27% | -36% | 23% |
| 6 hours | Copycat | 4364 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8542 | -39% | -62% | 18% |
| 24 hours | Copycat | 4223 | -32% | -66% | 12% |
| 24 hours | Not copycat | 8012 | +349% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5614 | -18% | -28% | +283% | -59% | -44% | -78% |
| skip: only … top traders still holding | 4290 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 3947 | -18% | -39% | -35% | -67% | +848% | -82% |
| skip: coin is … min old | 2567 | -4% | -9% | -14% | -23% | -26% | -48% |
| skip: market cap $… outside range | 1289 | -5% | -2% | -11% | -8% | -15% | -22% |
| skip: liquidity only $… | 794 | -42% | -100% | -54% | -100% | -22% | -100% |
| skip: no DEX Screener price yet | 557 | - | - | - | - | - | - |
| skip: top traders only bought $… | 473 | -18% | -6% | -22% | -12% | -28% | -36% |
| skip: already holding it | 107 | +4% | -31% | -20% | -59% | -23% | -87% |
| skip: bought it recently | 30 | -5% | -37% | -41% | -56% | -44% | -82% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
