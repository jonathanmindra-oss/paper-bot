# Paper-trading scoreboard

Updated 2026-11-30 03:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $43.03 (-13.9%) = cash $33.29 + open coins $9.74 (started $50.00)
- Closed trades: 4 | wins 1 | open 2
- Profit: -$7.46 | average win +$5.09 | average loss -$4.18
- Profit without the single best trade: -$12.55
- How trades ended: stop loss 3, take profit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| mihao | 11-29 03:51 | $5.00 | -16% |
| Peepleware | 11-30 03:00 | $4.25 | +32% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 20:40 | MoonBoy | -$2.08 | stop loss (-40%) |
| 11-29 07:28 | CEO | +$5.09 | take profit (+106%) |
| 11-29 07:41 | CEO | -$5.51 | stop loss (-100%) |
| 11-29 16:48 | MLGKxR8m | -$4.96 | stop loss (-100%) |

**Alert scorecard** (258 FOMO alerts logged, 6 bought; 121 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 217 | +12% | -20% | 29% | -16% | +12% |
| 6 hours | 130 | +2% | -51% | 22% | -100% | +3% |
| 24 hours | 3 | -44% | -42% | 0% | -15% | -58% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 20 alerts with no trending tag, 17 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 69 | +13% | -15% | 28% |
| 1 hour | Not trending | 129 | +15% | -30% | 29% |
| 1 hour | Graduated | 162 | +26% | -12% | 32% |
| 1 hour | Still bonding | 39 | -36% | -100% | 13% |
| 6 hours | Trending | 38 | +10% | -32% | 13% |
| 6 hours | Not trending | 91 | -1% | -69% | 25% |
| 6 hours | Graduated | 106 | +11% | -38% | 25% |
| 6 hours | Still bonding | 24 | -35% | -100% | 8% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 79 | +62% | -21% | 24% |
| 1 hour | Not copycat | 138 | -17% | -19% | 32% |
| 6 hours | Copycat | 62 | +40% | -40% | 27% |
| 6 hours | Not copycat | 68 | -33% | -53% | 16% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 3 | -44% | -42% | 0% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 121 | -23% | -16% | -35% | -31% | - | - |
| skip: top traders already selling | 75 | -39% | -37% | -54% | -78% | -74% | -74% |
| skip: only … top traders still holding | 65 | +130% | -29% | +172% | -77% | - | - |
| skip: coin is … min old | 49 | -4% | -2% | -25% | -27% | - | - |
| skip: liquidity only $… | 43 | -48% | -50% | -59% | -97% | -42% | -42% |
| skip: top traders only bought $… | 11 | +9% | -1% | -7% | -13% | - | - |
| skip: already holding it | 3 | +0% | +0% | - | - | - | - |
| skip: no DEX Screener price yet | 3 | - | - | - | - | - | - |
| skip: market cap $… outside range | 2 | +1% | +1% | -1% | -1% | - | - |
| skip: already up …% since the alert | 1 | - | - | -100% | -100% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $50.55 (+1.1%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
