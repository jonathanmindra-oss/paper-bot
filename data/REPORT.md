# Paper-trading scoreboard

Updated 2026-12-04 22:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $103.67 (+3.7%) = cash $95.45 + open coins $8.22 (started $100.00)
- Closed trades: 4 | wins 1 | open 1
- Profit: +$7.34 | average win +$24.45 | average loss -$5.70
- Profit without the single best trade: -$17.11
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $11.89 | -31% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-03 15:10 | LMEOW | -$5.55 | stop loss (-55%) |
| 12-03 21:35 | OPCAT | +$24.45 | take profit (+266%) |
| 12-04 20:05 | CHAIN | -$6.76 | stop loss (-56%) |
| 12-04 21:45 | qCAT | -$4.80 | stop loss (-42%) |

**Alert scorecard** (776 FOMO alerts logged, 5 bought; 323 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 731 | -17% | -14% | 31% | +23% | -18% |
| 6 hours | 650 | -34% | -39% | 24% | -21% | -34% |
| 24 hours | 355 | -21% | -49% | 20% | -81% | -21% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 317 | -15% | -14% | 27% |
| 1 hour | Not trending | 414 | -19% | -14% | 34% |
| 1 hour | Graduated | 634 | -11% | -10% | 33% |
| 1 hour | Still bonding | 97 | -62% | -100% | 21% |
| 6 hours | Trending | 279 | -25% | -28% | 25% |
| 6 hours | Not trending | 371 | -40% | -48% | 24% |
| 6 hours | Graduated | 562 | -27% | -31% | 27% |
| 6 hours | Still bonding | 88 | -77% | -100% | 8% |
| 24 hours | Trending | 167 | -4% | -48% | 16% |
| 24 hours | Not trending | 188 | -36% | -50% | 24% |
| 24 hours | Graduated | 302 | -13% | -41% | 21% |
| 24 hours | Still bonding | 53 | -65% | -100% | 13% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 229 | -6% | -10% | 37% |
| 1 hour | Not copycat | 502 | -22% | -19% | 28% |
| 6 hours | Copycat | 208 | -23% | -31% | 25% |
| 6 hours | Not copycat | 442 | -39% | -45% | 24% |
| 24 hours | Copycat | 110 | -4% | -44% | 16% |
| 24 hours | Not copycat | 245 | -29% | -54% | 22% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 323 | -14% | -19% | -37% | -40% | -26% | -66% |
| skip: top traders already selling | 186 | -29% | -28% | -53% | -71% | -66% | -76% |
| skip: only … top traders still holding | 155 | -48% | -57% | -56% | -80% | -38% | -82% |
| skip: market cap $… outside range | 144 | -0% | -1% | +0% | -1% | -9% | -7% |
| skip: liquidity only $… | 128 | -7% | -42% | -50% | -75% | +8% | -71% |
| skip: coin is … min old | 120 | +2% | -6% | -4% | -12% | +14% | -41% |
| skip: top traders only bought $… | 22 | +3% | -0% | +1% | +4% | -12% | -18% |
| skip: no DEX Screener price yet | 11 | - | - | - | - | - | - |
| skip: already holding it | 2 | -28% | -28% | -86% | -86% | -95% | -95% |
| skip: bought it recently | 2 | -18% | -18% | -45% | -45% | -93% | -93% |
| skip: already up …% since the alert | 1 | -66% | -66% | - | - | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $39.78 (-20.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
