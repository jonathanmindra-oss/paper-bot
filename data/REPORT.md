# Paper-trading scoreboard

Updated 2026-11-30 05:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $39.43 (-21.1%) = cash $35.33 + open coins $4.10 (started $50.00)
- Closed trades: 5 | wins 1 | open 1
- Profit: -$9.67 | average win +$5.09 | average loss -$3.69
- Profit without the single best trade: -$14.76
- How trades ended: stop loss 4, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -18% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |
| 11-30 04:55 | Peepleware | -$2.21 | stop loss (-51%) |

**Alert scorecard** (294 FOMO alerts logged, 6 bought; 128 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 253 | +2% | -27% | 26% | -1% | +2% |
| 6 hours | 163 | -11% | -64% | 20% | -100% | -11% |
| 24 hours | 15 | -32% | -18% | 7% | -14% | -37% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 83 | +4% | -19% | 27% |
| 1 hour | Not trending | 151 | +3% | -36% | 25% |
| 1 hour | Graduated | 190 | +16% | -18% | 29% |
| 1 hour | Still bonding | 47 | -47% | -100% | 11% |
| 6 hours | Trending | 59 | -15% | -59% | 15% |
| 6 hours | Not trending | 103 | -9% | -73% | 23% |
| 6 hours | Graduated | 131 | -2% | -47% | 24% |
| 6 hours | Still bonding | 32 | -49% | -100% | 6% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 79 | +62% | -21% | 24% |
| 1 hour | Not copycat | 174 | -26% | -34% | 28% |
| 6 hours | Copycat | 77 | +18% | -69% | 22% |
| 6 hours | Not copycat | 86 | -38% | -61% | 19% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 15 | -32% | -18% | 7% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 128 | -24% | -19% | -39% | -39% | - | - |
| skip: only … top traders still holding | 86 | +81% | -47% | +117% | -81% | -72% | -72% |
| skip: top traders already selling | 84 | -43% | -45% | -62% | -78% | -67% | -67% |
| skip: coin is … min old | 49 | -5% | -3% | -24% | -26% | -11% | -11% |
| skip: liquidity only $… | 48 | -53% | -67% | -52% | -84% | -34% | -42% |
| skip: top traders only bought $… | 12 | +8% | -0% | -7% | -13% | -18% | -18% |
| skip: already holding it | 3 | +16% | +1% | - | - | -13% | -13% |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.44 (+0.9%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
