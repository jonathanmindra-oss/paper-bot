# Paper-trading scoreboard

Updated 2026-12-15 18:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $51.14 (-48.9%) = cash $46.62 + open coins $4.52 (started $100.00)
- Closed trades: 197 | wins 57 | open 2
- Profit: -$47.02 | average win +$4.20 | average loss -$2.05
- Profit without the single best trade: -$59.66
- How trades ended: stop loss 139, take profit 56, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | -21% |
| BROK | 12-15 17:50 | $3.18 | -36% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 18:55 | CBK | -$1.73 | stop loss (-66%) |
| 12-14 21:55 | PQC | -$1.88 | stop loss (-75%) |
| 12-15 02:10 | rayray | -$1.95 | stop loss (-81%) |
| 12-15 01:05 | BERD | +$3.94 | take profit (+170%) |
| 12-15 02:40 | LUCI | -$1.06 | stop loss (-41%) |
| 12-15 02:40 | CSC | +$2.52 | take profit (+105%) |
| 12-15 02:55 | meehm | +$3.02 | take profit (+120%) |
| 12-15 10:20 | edgekit | -$1.52 | stop loss (-54%) |
| 12-15 13:30 | KESTREL | +$3.85 | take profit (+148%) |
| 12-15 17:30 | SMALLFRY | +$4.39 | take profit (+156%) |

**Alert scorecard** (10204 FOMO alerts logged, 199 bought; 3805 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9113 | -23% | -29% | 26% | +13% | -24% |
| 6 hours | 9012 | -37% | -56% | 19% | -34% | -37% |
| 24 hours | 8595 | +321% | -74% | 13% | -28% | +328% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3575 | -14% | -18% | 29% |
| 1 hour | Not trending | 5529 | -29% | -41% | 23% |
| 1 hour | Graduated | 7006 | -12% | -16% | 30% |
| 1 hour | Still bonding | 2103 | -60% | -100% | 10% |
| 6 hours | Trending | 3520 | -31% | -44% | 20% |
| 6 hours | Not trending | 5483 | -41% | -65% | 18% |
| 6 hours | Graduated | 6919 | -29% | -41% | 22% |
| 6 hours | Still bonding | 2089 | -66% | -100% | 7% |
| 24 hours | Trending | 3359 | -36% | -67% | 15% |
| 24 hours | Not trending | 5227 | +550% | -79% | 13% |
| 24 hours | Graduated | 6593 | -34% | -63% | 16% |
| 24 hours | Still bonding | 1998 | +1491% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3177 | -12% | -16% | 31% |
| 1 hour | Not copycat | 5936 | -29% | -39% | 23% |
| 6 hours | Copycat | 3137 | -28% | -43% | 22% |
| 6 hours | Not copycat | 5875 | -42% | -65% | 17% |
| 24 hours | Copycat | 3025 | -33% | -69% | 12% |
| 24 hours | Not copycat | 5570 | +512% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3805 | -19% | -32% | +426% | -66% | -44% | -84% |
| skip: only … top traders still holding | 3042 | -42% | -65% | -52% | -80% | -53% | -87% |
| skip: top traders already selling | 2821 | -25% | -41% | -43% | -69% | +1215% | -82% |
| skip: coin is … min old | 1739 | -4% | -9% | -16% | -26% | -27% | -53% |
| skip: market cap $… outside range | 939 | -4% | -1% | -10% | -6% | -10% | -16% |
| skip: liquidity only $… | 535 | -32% | -100% | -55% | -100% | -52% | -100% |
| skip: no DEX Screener price yet | 446 | - | - | - | - | - | - |
| skip: top traders only bought $… | 358 | -22% | -6% | -23% | -10% | -31% | -32% |
| skip: already holding it | 74 | +13% | -29% | -48% | -72% | -13% | -88% |
| skip: bought it recently | 22 | -18% | -41% | -57% | -68% | -73% | -84% |
| skip: already up …% since the alert | 21 | -10% | -37% | -74% | -80% | -89% | -94% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
