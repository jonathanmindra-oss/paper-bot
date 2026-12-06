# Paper-trading scoreboard

Updated 2026-12-06 18:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $64.01 (-36.0%) = cash $64.01 + open coins $0.00 (started $100.00)
- Closed trades: 68 | wins 17 | open 0
- Profit: -$35.99 | average win +$6.62 | average loss -$2.91
- Profit without the single best trade: -$48.63
- How trades ended: stop loss 51, take profit 17

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 23:35 | INU | -$1.56 | stop loss (-44%) |
| 12-06 02:05 | CHUCHU | -$1.47 | stop loss (-43%) |
| 12-06 03:10 | TEST | +$4.12 | take profit (+130%) |
| 12-06 03:25 | ALM | -$1.78 | stop loss (-49%) |
| 12-06 04:05 | inbox | +$3.96 | take profit (+120%) |
| 12-06 04:20 | pls | -$1.92 | stop loss (-51%) |
| 12-06 14:15 | Orion | +$5.06 | take profit (+148%) |
| 12-06 16:10 | FAIR | -$1.73 | stop loss (-44%) |
| 12-06 17:15 | ELEPHANT | +$3.95 | take profit (+110%) |
| 12-06 18:50 | abcdef | -$2.34 | stop loss (-58%) |

**Alert scorecard** (3024 FOMO alerts logged, 68 bought; 948 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2775 | -17% | -31% | 25% | +46% | -18% |
| 6 hours | 2663 | -36% | -54% | 19% | -30% | -36% |
| 24 hours | 2245 | -39% | -71% | 13% | +26% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1055 | -15% | -23% | 26% |
| 1 hour | Not trending | 1720 | -18% | -38% | 24% |
| 1 hour | Graduated | 2205 | -11% | -19% | 29% |
| 1 hour | Still bonding | 570 | -40% | -100% | 10% |
| 6 hours | Trending | 1011 | -31% | -45% | 18% |
| 6 hours | Not trending | 1652 | -39% | -60% | 20% |
| 6 hours | Graduated | 2127 | -30% | -40% | 22% |
| 6 hours | Still bonding | 536 | -60% | -100% | 7% |
| 24 hours | Trending | 863 | -32% | -66% | 13% |
| 24 hours | Not trending | 1382 | -43% | -76% | 13% |
| 24 hours | Graduated | 1803 | -32% | -60% | 15% |
| 24 hours | Still bonding | 442 | -65% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1121 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1654 | -20% | -44% | 22% |
| 6 hours | Copycat | 1110 | -30% | -36% | 23% |
| 6 hours | Not copycat | 1553 | -41% | -69% | 16% |
| 24 hours | Copycat | 997 | -35% | -65% | 11% |
| 24 hours | Not copycat | 1248 | -42% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 966 | -40% | -69% | -53% | -81% | -51% | -87% |
| skip: under … FOMO traders | 948 | -16% | -33% | +1958% | -65% | -64% | -86% |
| skip: top traders already selling | 756 | -25% | -42% | -47% | -66% | -60% | -80% |
| skip: coin is … min old | 548 | -6% | -10% | -15% | -24% | -21% | -52% |
| skip: market cap $… outside range | 319 | -5% | -3% | -7% | -5% | -20% | -15% |
| skip: liquidity only $… | 142 | +60% | -100% | -32% | -100% | -14% | -95% |
| skip: top traders only bought $… | 110 | -16% | -4% | -16% | -9% | -25% | -27% |
| skip: no DEX Screener price yet | 69 | - | - | - | - | - | - |
| skip: already holding it | 26 | +37% | -41% | -43% | -82% | +18% | -94% |
| skip: bought it recently | 8 | -47% | -46% | -74% | -80% | -95% | -93% |
| skip: already up …% since the alert | 6 | +29% | -58% | -81% | -87% | -91% | -92% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
