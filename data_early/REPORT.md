# Paper-trading scoreboard

Updated 2026-12-07 18:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $57.76 (-42.2%) = cash $57.76 + open coins $0.00 (started $100.00)
- Closed trades: 81 | wins 20 | open 0
- Profit: -$42.24 | average win +$6.30 | average loss -$2.76
- Profit without the single best trade: -$54.88
- How trades ended: stop loss 61, take profit 20

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 23:35 | HUWZbuhu | +$4.37 | take profit (+132%) |
| 12-07 00:40 | 👍 | -$2.80 | stop loss (-75%) |
| 12-07 05:55 | Singularity | -$1.69 | stop loss (-47%) |
| 12-07 07:40 | GOON | -$1.41 | stop loss (-40%) |
| 12-07 09:55 | DOOM | -$1.55 | stop loss (-46%) |
| 12-07 14:20 | BASALT | -$2.15 | stop loss (-66%) |
| 12-07 15:05 | HASH | -$1.37 | stop loss (-41%) |
| 12-07 15:40 | POPPY | +$4.23 | take profit (+145%) |
| 12-07 16:05 | Poppy | +$4.84 | take profit (+152%) |
| 12-07 17:10 | Thriller | -$1.82 | stop loss (-50%) |

**Alert scorecard** (3819 FOMO alerts logged, 81 bought; 1259 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3483 | -17% | -31% | 25% | +41% | -19% |
| 6 hours | 3282 | -37% | -55% | 19% | -33% | -37% |
| 24 hours | 2795 | -41% | -74% | 12% | +3% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1365 | -13% | -22% | 27% |
| 1 hour | Not trending | 2118 | -20% | -41% | 24% |
| 1 hour | Graduated | 2731 | -9% | -18% | 29% |
| 1 hour | Still bonding | 752 | -46% | -100% | 11% |
| 6 hours | Trending | 1278 | -32% | -46% | 19% |
| 6 hours | Not trending | 2004 | -40% | -62% | 19% |
| 6 hours | Graduated | 2579 | -30% | -40% | 22% |
| 6 hours | Still bonding | 703 | -64% | -100% | 7% |
| 24 hours | Trending | 1069 | -29% | -67% | 13% |
| 24 hours | Not trending | 1726 | -48% | -79% | 12% |
| 24 hours | Graduated | 2224 | -36% | -62% | 14% |
| 24 hours | Still bonding | 571 | -58% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1383 | -8% | -17% | 32% |
| 1 hour | Not copycat | 2100 | -23% | -45% | 21% |
| 6 hours | Copycat | 1278 | -28% | -36% | 24% |
| 6 hours | Not copycat | 2004 | -43% | -70% | 15% |
| 24 hours | Copycat | 1121 | -36% | -66% | 11% |
| 24 hours | Not copycat | 1674 | -44% | -81% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1259 | -19% | -36% | +1414% | -68% | -59% | -86% |
| skip: only … top traders still holding | 1224 | -39% | -69% | -54% | -80% | -49% | -88% |
| skip: top traders already selling | 1003 | -23% | -43% | -47% | -70% | -61% | -82% |
| skip: coin is … min old | 701 | -4% | -9% | -16% | -26% | -25% | -53% |
| skip: market cap $… outside range | 361 | -4% | -2% | -4% | -3% | -20% | -15% |
| skip: liquidity only $… | 175 | +32% | -100% | -41% | -100% | -27% | -95% |
| skip: top traders only bought $… | 128 | -16% | -4% | -15% | -7% | -26% | -28% |
| skip: no DEX Screener price yet | 93 | - | - | - | - | - | - |
| skip: already holding it | 30 | +50% | -40% | -46% | -80% | +10% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
