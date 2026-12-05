# Paper-trading scoreboard

Updated 2026-12-05 12:20 UTC. Fake money only.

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

**Alert scorecard** (2185 FOMO alerts logged, 49 bought; 660 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2010 | -12% | -27% | 26% | +70% | -14% |
| 6 hours | 1874 | -35% | -51% | 20% | -15% | -36% |
| 24 hours | 1109 | -34% | -71% | 14% | +72% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 790 | -15% | -23% | 26% |
| 1 hour | Not trending | 1220 | -10% | -32% | 26% |
| 1 hour | Graduated | 1626 | -9% | -17% | 30% |
| 1 hour | Still bonding | 384 | -25% | -100% | 12% |
| 6 hours | Trending | 741 | -36% | -45% | 18% |
| 6 hours | Not trending | 1133 | -34% | -55% | 22% |
| 6 hours | Graduated | 1522 | -29% | -37% | 23% |
| 6 hours | Still bonding | 352 | -62% | -100% | 6% |
| 24 hours | Trending | 465 | -22% | -69% | 14% |
| 24 hours | Not trending | 644 | -43% | -74% | 14% |
| 24 hours | Graduated | 915 | -24% | -62% | 16% |
| 24 hours | Still bonding | 194 | -80% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 924 | -13% | -17% | 30% |
| 1 hour | Not copycat | 1086 | -11% | -40% | 23% |
| 6 hours | Copycat | 862 | -31% | -37% | 23% |
| 6 hours | Not copycat | 1012 | -39% | -65% | 18% |
| 24 hours | Copycat | 492 | -22% | -69% | 11% |
| 24 hours | Not copycat | 617 | -44% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 670 | -39% | -66% | -60% | -82% | -30% | -87% |
| skip: under … FOMO traders | 660 | -15% | -33% | +2968% | -63% | -61% | -86% |
| skip: top traders already selling | 558 | -23% | -37% | -45% | -60% | -65% | -86% |
| skip: coin is … min old | 392 | -3% | -8% | -14% | -22% | -12% | -55% |
| skip: market cap $… outside range | 263 | -5% | -2% | -4% | -4% | -20% | -13% |
| skip: liquidity only $… | 101 | +104% | -100% | -15% | -100% | -73% | -95% |
| skip: top traders only bought $… | 75 | -14% | -4% | -13% | -7% | -31% | -28% |
| skip: no DEX Screener price yet | 41 | - | - | - | - | - | - |
| skip: already holding it | 22 | +53% | -39% | -34% | -80% | +115% | -96% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 4 | +58% | -58% | -76% | -70% | -93% | -93% |
| skip: bought it recently | 4 | -34% | -24% | -66% | -66% | -95% | -94% |

## Coinbase trend rules

- Not started yet.
