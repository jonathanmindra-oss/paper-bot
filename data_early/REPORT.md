# Paper-trading scoreboard

Updated 2026-12-05 10:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $70.73 (-29.3%) = cash $66.55 + open coins $4.18 (started $100.00)
- Closed trades: 48 | wins 12 | open 1
- Profit: -$29.20 | average win +$7.54 | average loss -$3.33
- Profit without the single best trade: -$41.84
- How trades ended: stop loss 36, take profit 12

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Freeze | 12-05 10:55 | $4.25 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 22:05 | $Aureus | -$2.32 | stop loss (-46%) |
| 12-05 00:15 | PI | -$3.76 | stop loss (-78%) |
| 12-05 00:55 | RETARDMAXXING | -$2.37 | stop loss (-51%) |
| 12-05 00:45 | 8qaUqpEv | +$4.61 | take profit (+105%) |
| 12-05 02:40 | 56A4As1E | -$3.07 | stop loss (-64%) |
| 12-05 04:15 | safecoin | +$4.68 | take profit (+107%) |
| 12-05 03:55 | DOOMO | -$2.73 | stop loss (-59%) |
| 12-05 03:30 | i=nu | -$2.06 | stop loss (-44%) |
| 12-05 07:40 | P=U55Y | -$2.25 | stop loss (-49%) |
| 12-05 09:50 | FREEZE | -$2.49 | stop loss (-56%) |

**Alert scorecard** (2135 FOMO alerts logged, 49 bought; 640 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1962 | -12% | -27% | 26% | +72% | -14% |
| 6 hours | 1832 | -36% | -51% | 20% | -15% | -37% |
| 24 hours | 1079 | -33% | -71% | 14% | +78% | -35% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 773 | -16% | -23% | 26% |
| 1 hour | Not trending | 1189 | -9% | -31% | 27% |
| 1 hour | Graduated | 1590 | -9% | -18% | 30% |
| 1 hour | Still bonding | 372 | -23% | -100% | 12% |
| 6 hours | Trending | 728 | -36% | -46% | 18% |
| 6 hours | Not trending | 1104 | -36% | -56% | 21% |
| 6 hours | Graduated | 1489 | -30% | -38% | 23% |
| 6 hours | Still bonding | 343 | -64% | -100% | 5% |
| 24 hours | Trending | 450 | -20% | -69% | 15% |
| 24 hours | Not trending | 629 | -42% | -73% | 14% |
| 24 hours | Graduated | 896 | -23% | -62% | 16% |
| 24 hours | Still bonding | 183 | -79% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 892 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1070 | -11% | -41% | 23% |
| 6 hours | Copycat | 842 | -33% | -38% | 21% |
| 6 hours | Not copycat | 990 | -39% | -66% | 18% |
| 24 hours | Copycat | 477 | -20% | -68% | 12% |
| 24 hours | Not copycat | 602 | -43% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 643 | -40% | -68% | -62% | -83% | -28% | -85% |
| skip: under … FOMO traders | 640 | -16% | -33% | +3062% | -64% | -61% | -85% |
| skip: top traders already selling | 554 | -23% | -37% | -45% | -60% | -65% | -86% |
| skip: coin is … min old | 382 | -3% | -7% | -17% | -23% | -12% | -55% |
| skip: market cap $… outside range | 261 | -5% | -2% | -4% | -4% | -20% | -13% |
| skip: liquidity only $… | 99 | +120% | -100% | -16% | -100% | -72% | -95% |
| skip: top traders only bought $… | 71 | -14% | -4% | -13% | -7% | -31% | -28% |
| skip: no DEX Screener price yet | 41 | - | - | - | - | - | - |
| skip: already holding it | 21 | +56% | -40% | -34% | -80% | +115% | -96% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 4 | +58% | -58% | -76% | -70% | -93% | -93% |
| skip: bought it recently | 4 | -34% | -24% | -66% | -66% | -95% | -94% |

## Coinbase trend rules

- Not started yet.
