# Paper-trading scoreboard

Updated 2026-12-05 09:15 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $73.87 (-26.1%) = cash $68.89 + open coins $4.98 (started $100.00)
- Closed trades: 47 | wins 12 | open 1
- Profit: -$26.71 | average win +$7.54 | average loss -$3.35
- Profit without the single best trade: -$39.35
- How trades ended: stop loss 35, take profit 12

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| FREEZE | 12-05 08:55 | $4.40 | +14% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 21:45 | qCAT | -$2.17 | stop loss (-42%) |
| 12-04 22:05 | $Aureus | -$2.32 | stop loss (-46%) |
| 12-05 00:15 | PI | -$3.76 | stop loss (-78%) |
| 12-05 00:55 | RETARDMAXXING | -$2.37 | stop loss (-51%) |
| 12-05 00:45 | 8qaUqpEv | +$4.61 | take profit (+105%) |
| 12-05 02:40 | 56A4As1E | -$3.07 | stop loss (-64%) |
| 12-05 04:15 | safecoin | +$4.68 | take profit (+107%) |
| 12-05 03:55 | DOOMO | -$2.73 | stop loss (-59%) |
| 12-05 03:30 | i=nu | -$2.06 | stop loss (-44%) |
| 12-05 07:40 | P=U55Y | -$2.25 | stop loss (-49%) |

**Alert scorecard** (2085 FOMO alerts logged, 48 bought; 621 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1929 | -12% | -27% | 26% | +75% | -14% |
| 6 hours | 1749 | -36% | -53% | 19% | -12% | -37% |
| 24 hours | 1051 | -33% | -71% | 14% | +79% | -35% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 756 | -16% | -24% | 26% |
| 1 hour | Not trending | 1173 | -9% | -31% | 27% |
| 1 hour | Graduated | 1564 | -9% | -18% | 30% |
| 1 hour | Still bonding | 365 | -23% | -100% | 11% |
| 6 hours | Trending | 695 | -36% | -45% | 18% |
| 6 hours | Not trending | 1054 | -36% | -58% | 21% |
| 6 hours | Graduated | 1421 | -30% | -39% | 23% |
| 6 hours | Still bonding | 328 | -64% | -100% | 5% |
| 24 hours | Trending | 441 | -19% | -69% | 15% |
| 24 hours | Not trending | 610 | -42% | -73% | 13% |
| 24 hours | Graduated | 871 | -23% | -63% | 15% |
| 24 hours | Still bonding | 180 | -79% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 880 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1049 | -11% | -41% | 23% |
| 6 hours | Copycat | 798 | -34% | -40% | 21% |
| 6 hours | Not copycat | 951 | -38% | -65% | 19% |
| 24 hours | Copycat | 461 | -20% | -69% | 11% |
| 24 hours | Not copycat | 590 | -43% | -75% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 628 | -41% | -69% | -62% | -83% | -28% | -86% |
| skip: under … FOMO traders | 621 | -17% | -33% | +3176% | -67% | -61% | -85% |
| skip: top traders already selling | 551 | -22% | -37% | -45% | -63% | -65% | -86% |
| skip: coin is … min old | 365 | -3% | -7% | -17% | -24% | -12% | -56% |
| skip: market cap $… outside range | 256 | -5% | -2% | -4% | -4% | -19% | -12% |
| skip: liquidity only $… | 92 | +122% | -100% | -18% | -100% | -72% | -95% |
| skip: top traders only bought $… | 69 | -14% | -4% | -11% | -5% | -29% | -27% |
| skip: no DEX Screener price yet | 41 | - | - | - | - | - | - |
| skip: already holding it | 21 | +63% | -39% | -33% | -82% | +115% | -96% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | - | - |
| skip: already up …% since the alert | 4 | +58% | -58% | -76% | -70% | -93% | -93% |
| skip: bought it recently | 4 | -34% | -24% | -61% | -49% | -95% | -94% |

## Coinbase trend rules

- Not started yet.
