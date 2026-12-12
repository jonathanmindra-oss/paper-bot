# Paper-trading scoreboard

Updated 2026-12-12 14:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $73.17 (-26.8%) = cash $73.17 + open coins $0.00 (started $100.00)
- Closed trades: 15 | wins 2 | open 0
- Profit: -$26.83 | average win +$16.61 | average loss -$4.62
- Profit without the single best trade: -$51.28
- How trades ended: stop loss 12, take profit 2, time limit 1

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 02:40 | 56A4As1E | -$6.64 | stop loss (-64%) |
| 12-05 19:05 | pode | -$3.95 | stop loss (-40%) |
| 12-06 16:10 | FAIR | -$4.30 | stop loss (-46%) |
| 12-09 19:40 | TECH | -$1.04 | time limit (-10%) |
| 12-08 02:30 | XStrategy | +$8.78 | take profit (+105%) |
| 12-08 19:35 | seih88Pk | -$5.70 | stop loss (-59%) |
| 12-09 23:45 | CAT | -$4.72 | stop loss (-52%) |
| 12-10 06:30 | DEKO | -$3.57 | stop loss (-41%) |
| 12-10 00:50 | RUNES | -$3.85 | stop loss (-44%) |
| 12-10 15:40 | LHASO | -$4.07 | stop loss (-52%) |

**Alert scorecard** (3264 FOMO alerts logged, 15 bought; 1820 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3029 | -17% | -16% | 30% | -24% | -17% |
| 6 hours | 2988 | -30% | -37% | 22% | -53% | -29% |
| 24 hours | 2707 | -32% | -61% | 17% | -70% | -32% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1296 | -12% | -16% | 29% |
| 1 hour | Not trending | 1729 | -21% | -16% | 30% |
| 1 hour | Graduated | 2609 | -10% | -12% | 32% |
| 1 hour | Still bonding | 417 | -58% | -100% | 14% |
| 6 hours | Trending | 1282 | -26% | -36% | 22% |
| 6 hours | Not trending | 1702 | -32% | -38% | 23% |
| 6 hours | Graduated | 2579 | -24% | -31% | 24% |
| 6 hours | Still bonding | 406 | -63% | -100% | 11% |
| 24 hours | Trending | 1166 | -28% | -57% | 17% |
| 24 hours | Not trending | 1537 | -36% | -64% | 17% |
| 24 hours | Graduated | 2322 | -29% | -55% | 18% |
| 24 hours | Still bonding | 382 | -55% | -100% | 10% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 765 | -4% | -12% | 34% |
| 1 hour | Not copycat | 2264 | -21% | -18% | 28% |
| 6 hours | Copycat | 761 | -22% | -32% | 22% |
| 6 hours | Not copycat | 2227 | -32% | -39% | 23% |
| 24 hours | Copycat | 678 | -31% | -60% | 12% |
| 24 hours | Not copycat | 2029 | -33% | -61% | 18% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1820 | -10% | -13% | -21% | -33% | -40% | -66% |
| skip: top traders already selling | 822 | -21% | -30% | -42% | -62% | -50% | -78% |
| skip: only … top traders still holding | 739 | -33% | -44% | -42% | -68% | -39% | -81% |
| skip: coin is … min old | 543 | -1% | -6% | -9% | -16% | -13% | -46% |
| skip: liquidity only $… | 521 | -19% | -37% | -39% | -58% | -32% | -72% |
| skip: market cap $… outside range | 393 | -2% | -1% | -6% | -3% | -15% | -12% |
| skip: top traders only bought $… | 118 | -4% | -1% | -4% | -1% | -12% | -15% |
| skip: no DEX Screener price yet | 100 | - | - | - | - | - | - |
| skip: already holding it | 8 | -37% | -30% | -65% | -76% | -71% | -87% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |
| skip: already up …% since the alert | 2 | -67% | -67% | -79% | -79% | -90% | -90% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.78 (-16.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
