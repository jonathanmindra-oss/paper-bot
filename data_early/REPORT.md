# Paper-trading scoreboard

Updated 2026-12-22 06:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $13.94 (-86.1%) = cash $11.33 + open coins $2.61 (started $100.00)
- Closed trades: 310 | wins 80 | open 1
- Profit: -$86.67 | average win +$3.89 | average loss -$1.73
- Profit without the single best trade: -$99.31
- How trades ended: stop loss 228, take profit 78, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| oli | 12-22 06:45 | $2.00 | +31% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 00:15 | LANA | -$1.28 | stop loss (-63%) |
| 12-22 00:20 | Pilly | +$8.10 | take profit (+415%) |
| 12-22 01:05 | after | -$0.96 | stop loss (-47%) |
| 12-22 02:10 | fun | -$0.92 | stop loss (-45%) |
| 12-22 02:05 | BITCOIN | -$1.50 | stop loss (-74%) |
| 12-22 03:25 | PERC | -$1.50 | stop loss (-75%) |
| 12-22 05:35 | jesus | -$0.84 | stop loss (-41%) |
| 12-22 05:10 | Light | -$0.96 | stop loss (-47%) |
| 12-22 05:45 | SOLT | +$2.17 | take profit (+113%) |
| 12-22 06:15 | RYOSHI | +$2.34 | take profit (+121%) |

**Alert scorecard** (15905 FOMO alerts logged, 311 bought; 6272 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 14372 | -21% | -28% | 26% | +5% | -21% |
| 6 hours | 14149 | +0% | -53% | 19% | -18% | +1% |
| 24 hours | 13472 | +195% | -72% | 15% | -15% | +200% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5557 | -10% | -18% | 29% |
| 1 hour | Not trending | 8792 | -27% | -39% | 24% |
| 1 hour | Graduated | 11186 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3182 | -58% | -100% | 10% |
| 6 hours | Trending | 5481 | -26% | -41% | 21% |
| 6 hours | Not trending | 8653 | +17% | -62% | 18% |
| 6 hours | Graduated | 11012 | +20% | -38% | 22% |
| 6 hours | Still bonding | 3133 | -68% | -100% | 7% |
| 24 hours | Trending | 5211 | -26% | -64% | 17% |
| 24 hours | Not trending | 8246 | +335% | -78% | 13% |
| 24 hours | Graduated | 10455 | -27% | -61% | 17% |
| 24 hours | Still bonding | 3013 | +967% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4653 | -11% | -17% | 30% |
| 1 hour | Not copycat | 9719 | -25% | -34% | 24% |
| 6 hours | Copycat | 4613 | -24% | -42% | 22% |
| 6 hours | Not copycat | 9536 | +12% | -60% | 18% |
| 24 hours | Copycat | 4442 | -33% | -67% | 12% |
| 24 hours | Not copycat | 9030 | +307% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6272 | -17% | -28% | +253% | -58% | -37% | -76% |
| skip: only … top traders still holding | 4698 | -40% | -62% | -52% | -78% | -53% | -86% |
| skip: top traders already selling | 4420 | -16% | -39% | -35% | -67% | +781% | -81% |
| skip: coin is … min old | 2921 | -4% | -8% | -13% | -23% | -23% | -48% |
| skip: market cap $… outside range | 1371 | -5% | -2% | +350% | -8% | -16% | -24% |
| skip: liquidity only $… | 859 | -40% | -100% | -56% | -100% | -27% | -100% |
| skip: no DEX Screener price yet | 604 | - | - | - | - | - | - |
| skip: top traders only bought $… | 526 | -19% | -6% | -23% | -13% | -31% | -40% |
| skip: already holding it | 121 | +3% | -31% | -21% | -58% | +4% | -84% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
