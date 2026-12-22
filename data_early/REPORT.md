# Paper-trading scoreboard

Updated 2026-12-22 17:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $8.44 (-91.6%) = cash $7.12 + open coins $1.32 (started $100.00)
- Closed trades: 320 | wins 82 | open 1
- Profit: -$90.88 | average win +$3.85 | average loss -$1.71
- Profit without the single best trade: -$103.52
- How trades ended: stop loss 236, take profit 80, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PS2 | 12-22 15:05 | $2.00 | -34% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 14:10 | oli | -$0.89 | stop loss (-44%) |
| 12-22 07:50 | auracat | +$2.05 | take profit (+106%) |
| 12-22 09:10 | うみ | -$0.88 | stop loss (-43%) |
| 12-22 13:10 | ROOT | -$0.94 | stop loss (-46%) |
| 12-22 14:15 | CREW | -$0.86 | stop loss (-42%) |
| 12-22 15:05 | PI | -$1.64 | stop loss (-82%) |
| 12-22 16:05 | RATS | -$1.21 | stop loss (-60%) |
| 12-22 16:15 | GNCE | -$0.97 | stop loss (-48%) |
| 12-22 16:40 | SHIELD | -$1.19 | stop loss (-59%) |
| 12-22 17:15 | USERZERO | +$2.32 | take profit (+120%) |

**Alert scorecard** (16323 FOMO alerts logged, 321 bought; 6503 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 14763 | -20% | -28% | 26% | +4% | -21% |
| 6 hours | 14553 | +0% | -53% | 19% | -14% | +0% |
| 24 hours | 13763 | +225% | -73% | 14% | -16% | +230% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5737 | -10% | -18% | 29% |
| 1 hour | Not trending | 9003 | -27% | -39% | 24% |
| 1 hour | Graduated | 11495 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3264 | -57% | -100% | 10% |
| 6 hours | Trending | 5647 | -25% | -40% | 21% |
| 6 hours | Not trending | 8883 | +16% | -62% | 18% |
| 6 hours | Graduated | 11321 | +19% | -37% | 23% |
| 6 hours | Still bonding | 3228 | -66% | -100% | 8% |
| 24 hours | Trending | 5336 | -27% | -65% | 17% |
| 24 hours | Not trending | 8412 | +385% | -78% | 13% |
| 24 hours | Graduated | 10678 | +18% | -61% | 17% |
| 24 hours | Still bonding | 3081 | +944% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4768 | -11% | -17% | 30% |
| 1 hour | Not copycat | 9995 | -25% | -35% | 24% |
| 6 hours | Copycat | 4688 | -24% | -41% | 22% |
| 6 hours | Not copycat | 9865 | +12% | -60% | 18% |
| 24 hours | Copycat | 4534 | -34% | -68% | 12% |
| 24 hours | Not copycat | 9229 | +352% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6503 | -16% | -28% | +244% | -58% | -37% | -76% |
| skip: only … top traders still holding | 4807 | -40% | -62% | -52% | -79% | -54% | -86% |
| skip: top traders already selling | 4550 | -16% | -39% | -35% | -66% | +764% | -82% |
| skip: coin is … min old | 3017 | -3% | -8% | -12% | -22% | -24% | -48% |
| skip: market cap $… outside range | 1394 | -5% | -2% | +341% | -8% | +357% | -24% |
| skip: liquidity only $… | 873 | -41% | -100% | -57% | -100% | -28% | -100% |
| skip: no DEX Screener price yet | 611 | - | - | - | - | - | - |
| skip: top traders only bought $… | 544 | -19% | -6% | -22% | -13% | -31% | -40% |
| skip: already holding it | 132 | +0% | -31% | -22% | -58% | +3% | -85% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
