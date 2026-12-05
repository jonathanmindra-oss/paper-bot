# Paper-trading scoreboard

Updated 2026-12-05 15:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $68.79 (-31.2%) = cash $68.79 + open coins $0.00 (started $100.00)
- Closed trades: 49 | wins 12 | open 0
- Profit: -$31.21 | average win +$7.54 | average loss -$3.29
- Profit without the single best trade: -$43.85
- How trades ended: stop loss 37, take profit 12

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 00:15 | PI | -$3.76 | stop loss (-78%) |
| 12-05 00:55 | RETARDMAXXING | -$2.37 | stop loss (-51%) |
| 12-05 00:45 | 8qaUqpEv | +$4.61 | take profit (+105%) |
| 12-05 02:40 | 56A4As1E | -$3.07 | stop loss (-64%) |
| 12-05 04:15 | safecoin | +$4.68 | take profit (+107%) |
| 12-05 03:55 | DOOMO | -$2.73 | stop loss (-59%) |
| 12-05 03:30 | i=nu | -$2.06 | stop loss (-44%) |
| 12-05 07:40 | P=U55Y | -$2.25 | stop loss (-49%) |
| 12-05 09:50 | FREEZE | -$2.49 | stop loss (-56%) |
| 12-05 11:05 | Freeze | -$2.01 | stop loss (-46%) |

**Alert scorecard** (2260 FOMO alerts logged, 49 bought; 699 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2099 | -12% | -26% | 26% | +70% | -14% |
| 6 hours | 1948 | -35% | -50% | 20% | -18% | -35% |
| 24 hours | 1228 | -37% | -72% | 13% | +39% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 820 | -15% | -21% | 27% |
| 1 hour | Not trending | 1279 | -11% | -32% | 26% |
| 1 hour | Graduated | 1684 | -8% | -16% | 30% |
| 1 hour | Still bonding | 415 | -30% | -100% | 11% |
| 6 hours | Trending | 767 | -36% | -45% | 18% |
| 6 hours | Not trending | 1181 | -34% | -55% | 22% |
| 6 hours | Graduated | 1579 | -29% | -38% | 23% |
| 6 hours | Still bonding | 369 | -60% | -100% | 7% |
| 24 hours | Trending | 510 | -23% | -69% | 14% |
| 24 hours | Not trending | 718 | -46% | -76% | 12% |
| 24 hours | Graduated | 1000 | -26% | -62% | 15% |
| 24 hours | Still bonding | 228 | -82% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 960 | -13% | -17% | 30% |
| 1 hour | Not copycat | 1139 | -12% | -40% | 23% |
| 6 hours | Copycat | 884 | -30% | -37% | 24% |
| 6 hours | Not copycat | 1064 | -39% | -64% | 18% |
| 24 hours | Copycat | 551 | -24% | -68% | 11% |
| 24 hours | Not copycat | 677 | -47% | -78% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 705 | -39% | -65% | -57% | -80% | -37% | -87% |
| skip: under … FOMO traders | 699 | -15% | -30% | +2750% | -64% | -62% | -85% |
| skip: top traders already selling | 564 | -23% | -38% | -46% | -62% | -66% | -87% |
| skip: coin is … min old | 410 | -4% | -7% | -12% | -21% | -10% | -54% |
| skip: market cap $… outside range | 270 | -5% | -2% | -4% | -4% | -22% | -15% |
| skip: liquidity only $… | 107 | +102% | -100% | -17% | -100% | -73% | -95% |
| skip: top traders only bought $… | 78 | -18% | -4% | -14% | -8% | -33% | -32% |
| skip: no DEX Screener price yet | 41 | - | - | - | - | - | - |
| skip: already holding it | 22 | +53% | -39% | -39% | -84% | +63% | -95% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 4 | +58% | -58% | -79% | -79% | -93% | -93% |
| skip: bought it recently | 4 | -34% | -24% | -66% | -66% | -95% | -94% |

## Coinbase trend rules

- Not started yet.
