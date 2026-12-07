# Paper-trading scoreboard

Updated 2026-12-07 19:00 UTC. Fake money only.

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

**Alert scorecard** (3842 FOMO alerts logged, 81 bought; 1260 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3496 | -17% | -31% | 25% | +41% | -19% |
| 6 hours | 3289 | -37% | -55% | 19% | -33% | -37% |
| 24 hours | 2807 | -41% | -74% | 12% | +3% | -42% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1368 | -13% | -22% | 27% |
| 1 hour | Not trending | 2128 | -20% | -41% | 24% |
| 1 hour | Graduated | 2743 | -9% | -18% | 30% |
| 1 hour | Still bonding | 753 | -46% | -100% | 10% |
| 6 hours | Trending | 1282 | -32% | -46% | 19% |
| 6 hours | Not trending | 2007 | -40% | -62% | 19% |
| 6 hours | Graduated | 2584 | -29% | -40% | 22% |
| 6 hours | Still bonding | 705 | -64% | -100% | 7% |
| 24 hours | Trending | 1075 | -29% | -66% | 14% |
| 24 hours | Not trending | 1732 | -48% | -79% | 12% |
| 24 hours | Graduated | 2236 | -36% | -62% | 14% |
| 24 hours | Still bonding | 571 | -58% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1390 | -9% | -17% | 32% |
| 1 hour | Not copycat | 2106 | -23% | -46% | 21% |
| 6 hours | Copycat | 1280 | -28% | -36% | 24% |
| 6 hours | Not copycat | 2009 | -43% | -70% | 15% |
| 24 hours | Copycat | 1124 | -36% | -66% | 11% |
| 24 hours | Not copycat | 1683 | -44% | -81% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1260 | -18% | -36% | +1411% | -69% | -59% | -86% |
| skip: only … top traders still holding | 1229 | -39% | -69% | -54% | -80% | -49% | -88% |
| skip: top traders already selling | 1012 | -23% | -44% | -47% | -70% | -61% | -82% |
| skip: coin is … min old | 704 | -4% | -9% | -16% | -26% | -25% | -53% |
| skip: market cap $… outside range | 361 | -4% | -2% | -4% | -3% | -20% | -15% |
| skip: liquidity only $… | 177 | +31% | -100% | -41% | -100% | -27% | -95% |
| skip: top traders only bought $… | 131 | -16% | -4% | -15% | -7% | -26% | -27% |
| skip: no DEX Screener price yet | 94 | - | - | - | - | - | - |
| skip: already holding it | 30 | +50% | -40% | -46% | -80% | +6% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -75% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
