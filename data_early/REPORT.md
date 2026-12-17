# Paper-trading scoreboard

Updated 2026-12-17 00:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $32.87 (-67.1%) = cash $21.74 + open coins $11.13 (started $100.00)
- Closed trades: 218 | wins 59 | open 4
- Profit: -$67.97 | average win +$4.15 | average loss -$1.97
- Profit without the single best trade: -$80.61
- How trades ended: stop loss 158, take profit 58, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +11% |
| ODALL | 12-15 21:10 | $3.02 | +1% |
| REPO | 12-16 19:25 | $2.09 | +26% |
| OUTBID | 12-17 00:20 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-16 12:45 | SALARY | -$1.30 | stop loss (-51%) |
| 12-16 13:55 | AGENQ | -$1.26 | stop loss (-53%) |
| 12-16 15:35 | BLOCKFLY | -$1.04 | stop loss (-45%) |
| 12-16 16:00 | RiskOn | -$1.71 | stop loss (-78%) |
| 12-16 20:00 | Moneycoin | -$0.90 | stop loss (-42%) |
| 12-16 19:45 | BEANIE | +$3.07 | take profit (+152%) |
| 12-16 21:00 | 🛡️ | -$1.38 | stop loss (-61%) |
| 12-16 23:35 | BOOMER | -$0.91 | stop loss (-41%) |
| 12-16 22:25 | REVV | -$0.95 | stop loss (-43%) |
| 12-16 23:15 | XingXing | -$1.77 | stop loss (-85%) |

**Alert scorecard** (11800 FOMO alerts logged, 222 bought; 4265 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 10589 | -21% | -28% | 26% | +12% | -21% |
| 6 hours | 10298 | -35% | -54% | 19% | -26% | -35% |
| 24 hours | 9495 | +288% | -73% | 14% | -24% | +295% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4150 | -13% | -18% | 28% |
| 1 hour | Not trending | 6430 | -26% | -38% | 24% |
| 1 hour | Graduated | 8277 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2308 | -59% | -100% | 10% |
| 6 hours | Trending | 4020 | -29% | -43% | 20% |
| 6 hours | Not trending | 6269 | -39% | -62% | 18% |
| 6 hours | Graduated | 8032 | -26% | -40% | 22% |
| 6 hours | Still bonding | 2262 | -67% | -100% | 7% |
| 24 hours | Trending | 3741 | -34% | -66% | 15% |
| 24 hours | Not trending | 5745 | +498% | -78% | 13% |
| 24 hours | Graduated | 7320 | -31% | -62% | 16% |
| 24 hours | Still bonding | 2171 | +1366% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3800 | -8% | -15% | 31% |
| 1 hour | Not copycat | 6789 | -28% | -38% | 23% |
| 6 hours | Copycat | 3707 | -23% | -40% | 22% |
| 6 hours | Not copycat | 6591 | -42% | -64% | 17% |
| 24 hours | Copycat | 3351 | -31% | -68% | 12% |
| 24 hours | Not copycat | 6144 | +462% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4265 | -18% | -30% | +384% | -63% | -46% | -83% |
| skip: only … top traders still holding | 3428 | -42% | -64% | -53% | -79% | -53% | -87% |
| skip: top traders already selling | 3303 | -17% | -39% | -36% | -67% | +1101% | -82% |
| skip: coin is … min old | 2046 | -5% | -9% | -17% | -26% | -28% | -52% |
| skip: market cap $… outside range | 1169 | -5% | -2% | -11% | -8% | -13% | -19% |
| skip: liquidity only $… | 605 | -34% | -100% | -54% | -100% | -50% | -100% |
| skip: no DEX Screener price yet | 503 | - | - | - | - | - | - |
| skip: top traders only bought $… | 382 | -16% | -5% | -24% | -11% | -33% | -36% |
| skip: already holding it | 86 | +7% | -24% | -45% | -69% | -14% | -87% |
| skip: already up …% since the alert | 23 | -10% | -37% | -73% | -77% | -87% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
