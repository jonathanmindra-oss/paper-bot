# Paper-trading scoreboard

Updated 2026-11-30 04:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $42.63 (-14.7%) = cash $33.29 + open coins $9.34 (started $50.00)
- Closed trades: 4 | wins 1 | open 2
- Profit: -$7.46 | average win +$5.09 | average loss -$4.18
- Profit without the single best trade: -$12.55
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -17% |
| Peepleware | 11-30 03:00 | $4.25 | +23% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |

**Alert scorecard** (265 FOMO alerts logged, 6 bought; 123 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 223 | +11% | -20% | 30% | -1% | +12% |
| 6 hours | 140 | -3% | -56% | 21% | -100% | -2% |
| 24 hours | 6 | -47% | -52% | 0% | -15% | -53% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 72 | +14% | -14% | 29% |
| 1 hour | Not trending | 132 | +14% | -30% | 29% |
| 1 hour | Graduated | 167 | +26% | -11% | 33% |
| 1 hour | Still bonding | 40 | -38% | -100% | 12% |
| 6 hours | Trending | 45 | +1% | -43% | 16% |
| 6 hours | Not trending | 94 | -4% | -73% | 24% |
| 6 hours | Graduated | 113 | +7% | -40% | 25% |
| 6 hours | Still bonding | 27 | -42% | -100% | 7% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 79 | +62% | -21% | 24% |
| 1 hour | Not copycat | 144 | -17% | -17% | 33% |
| 6 hours | Copycat | 66 | +33% | -56% | 26% |
| 6 hours | Not copycat | 74 | -34% | -56% | 18% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 6 | -47% | -52% | 0% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 123 | -24% | -18% | -36% | -34% | - | - |
| skip: top traders already selling | 79 | -40% | -37% | -57% | -80% | -67% | -67% |
| skip: only … top traders still holding | 67 | +127% | -27% | +145% | -81% | -71% | -71% |
| skip: coin is … min old | 49 | -5% | -2% | -25% | -27% | - | - |
| skip: liquidity only $… | 44 | -48% | -50% | -52% | -84% | -42% | -42% |
| skip: top traders only bought $… | 11 | +8% | -0% | -7% | -13% | - | - |
| skip: already holding it | 3 | +16% | +1% | - | - | -16% | -16% |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.52 (+1.0%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
