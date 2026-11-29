# Paper-trading scoreboard

Updated 2026-11-29 23:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $40.99 (-18.0%) = cash $40.99 + open coins $0.00 (started $50.00)
- Closed trades: 2 | wins 0 | open 0
- Profit: -$9.01 | average win +$0.00 | average loss -$4.50
- Profit without the single best trade: -$5.00
- How trades ended: stop loss 2

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-29 16:48 | MLGKxR8m | -$5.00 | stop loss (-100%) |
| 11-29 17:35 | capy | -$4.01 | stop loss (-89%) |

**Alert scorecard** (170 FOMO alerts logged, 2 bought; 115 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 137 | +26% | -19% | 28% | -94% | +27% |
| 6 hours | 36 | -68% | -82% | 6% | -97% | -66% |

Fees + slippage on a $5 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 4 alerts with no trending tag, 1 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 51 | +22% | -14% | 29% |
| 1 hour | Not trending | 83 | +29% | -30% | 25% |
| 1 hour | Graduated | 112 | +37% | -11% | 30% |
| 1 hour | Still bonding | 24 | -26% | -100% | 12% |
| 6 hours | Trending | 6 | -57% | -51% | 0% |
| 6 hours | Not trending | 27 | -71% | -84% | 7% |
| 6 hours | Graduated | 29 | -60% | -77% | 7% |
| 6 hours | Still bonding | 7 | -100% | -100% | 0% |
| 24 hours | Trending | 0 | - | - | - |
| 24 hours | Not trending | 0 | - | - | - |
| 24 hours | Graduated | 0 | - | - | - |
| 24 hours | Still bonding | 0 | - | - | - |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 62 | +86% | -15% | 27% |
| 1 hour | Not copycat | 75 | -24% | -27% | 28% |
| 6 hours | Copycat | 13 | -70% | -79% | 0% |
| 6 hours | Not copycat | 23 | -67% | -100% | 9% |
| 24 hours | Copycat | 0 | - | - | - |
| 24 hours | Not copycat | 0 | - | - | - |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 115 | -27% | -30% | -52% | -75% | - | - |
| skip: top traders already selling | 60 | -36% | -33% | -74% | -80% | - | - |
| skip: coin is … min old | 38 | -13% | -9% | -24% | -43% | - | - |
| skip: only … top traders still holding | 37 | +209% | -27% | -69% | -81% | - | - |
| skip: liquidity only $… | 19 | -67% | -100% | -100% | -100% | - | - |
| skip: market cap $… outside range | 6 | +31% | +25% | - | - | - | - |
| skip: top traders only bought $… | 6 | +7% | +5% | -13% | -13% | - | - |
| skip: no DEX Screener price yet | 2 | - | - | - | - | - | - |

## Coinbase trend rules

- Not started yet.
