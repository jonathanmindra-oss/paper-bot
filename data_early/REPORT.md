# Paper-trading scoreboard

Updated 2026-12-07 00:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $60.87 (-39.1%) = cash $57.79 + open coins $3.08 (started $100.00)
- Closed trades: 72 | wins 18 | open 1
- Profit: -$38.52 | average win +$6.50 | average loss -$2.88
- Profit without the single best trade: -$51.16
- How trades ended: stop loss 54, take profit 18

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| 👍 | 12-06 23:40 | $3.69 | -16% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 04:05 | inbox | +$3.96 | take profit (+120%) |
| 12-06 04:20 | pls | -$1.92 | stop loss (-51%) |
| 12-06 14:15 | Orion | +$5.06 | take profit (+148%) |
| 12-06 16:10 | FAIR | -$1.73 | stop loss (-44%) |
| 12-06 17:15 | ELEPHANT | +$3.95 | take profit (+110%) |
| 12-06 18:50 | abcdef | -$2.34 | stop loss (-58%) |
| 12-06 19:10 | CAT | -$2.52 | stop loss (-65%) |
| 12-06 19:45 | SCUM | -$1.96 | stop loss (-52%) |
| 12-06 22:30 | Cockroach | -$2.42 | stop loss (-67%) |
| 12-06 23:35 | HUWZbuhu | +$4.37 | take profit (+132%) |

**Alert scorecard** (3244 FOMO alerts logged, 73 bought; 1053 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2949 | -15% | -30% | 26% | +48% | -17% |
| 6 hours | 2787 | -37% | -55% | 19% | -31% | -37% |
| 24 hours | 2459 | -41% | -73% | 12% | +13% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1142 | -12% | -22% | 28% |
| 1 hour | Not trending | 1807 | -17% | -38% | 25% |
| 1 hour | Graduated | 2345 | -8% | -18% | 30% |
| 1 hour | Still bonding | 604 | -41% | -100% | 11% |
| 6 hours | Trending | 1063 | -31% | -45% | 19% |
| 6 hours | Not trending | 1724 | -40% | -61% | 19% |
| 6 hours | Graduated | 2216 | -30% | -40% | 22% |
| 6 hours | Still bonding | 571 | -62% | -100% | 6% |
| 24 hours | Trending | 931 | -33% | -66% | 13% |
| 24 hours | Not trending | 1528 | -46% | -79% | 12% |
| 24 hours | Graduated | 1968 | -35% | -62% | 14% |
| 24 hours | Still bonding | 491 | -67% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1185 | -9% | -16% | 31% |
| 1 hour | Not copycat | 1764 | -19% | -43% | 22% |
| 6 hours | Copycat | 1121 | -30% | -36% | 23% |
| 6 hours | Not copycat | 1666 | -41% | -70% | 16% |
| 24 hours | Copycat | 1059 | -37% | -66% | 11% |
| 24 hours | Not copycat | 1400 | -45% | -79% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1053 | -17% | -36% | +1791% | -67% | -63% | -86% |
| skip: only … top traders still holding | 1029 | -38% | -68% | -54% | -82% | -55% | -88% |
| skip: top traders already selling | 836 | -20% | -41% | -48% | -67% | -61% | -80% |
| skip: coin is … min old | 584 | -5% | -10% | -14% | -24% | -24% | -53% |
| skip: market cap $… outside range | 331 | -4% | -2% | -7% | -5% | -21% | -16% |
| skip: liquidity only $… | 153 | +48% | -100% | -36% | -100% | -19% | -95% |
| skip: top traders only bought $… | 114 | -16% | -4% | -16% | -9% | -23% | -26% |
| skip: no DEX Screener price yet | 74 | - | - | - | - | - | - |
| skip: already holding it | 28 | +56% | -39% | -45% | -84% | +18% | -94% |
| skip: bought it recently | 9 | +4% | -44% | -74% | -80% | -87% | -92% |
| skip: already up …% since the alert | 7 | +29% | -58% | -80% | -81% | -92% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
