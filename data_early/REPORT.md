# Paper-trading scoreboard

Updated 2026-12-16 22:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.43 (-64.6%) = cash $23.09 + open coins $12.34 (started $100.00)
- Closed trades: 215 | wins 59 | open 5
- Profit: -$64.34 | average win +$4.15 | average loss -$1.98
- Profit without the single best trade: -$76.98
- How trades ended: stop loss 155, take profit 58, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +11% |
| ODALL | 12-15 21:10 | $3.02 | +3% |
| REPO | 12-16 19:25 | $2.09 | -4% |
| BOOMER | 12-16 21:15 | $2.14 | -14% |
| REVV | 12-16 22:15 | $2.14 | -11% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-16 07:05 | Miipʉvʉchi | +$2.38 | take profit (+102%) |
| 12-16 07:25 | YAPP | -$1.18 | stop loss (-45%) |
| 12-16 13:00 | TITS | -$1.50 | stop loss (-59%) |
| 12-16 12:45 | SALARY | -$1.30 | stop loss (-51%) |
| 12-16 13:55 | AGENQ | -$1.26 | stop loss (-53%) |
| 12-16 15:35 | BLOCKFLY | -$1.04 | stop loss (-45%) |
| 12-16 16:00 | RiskOn | -$1.71 | stop loss (-78%) |
| 12-16 20:00 | Moneycoin | -$0.90 | stop loss (-42%) |
| 12-16 19:45 | BEANIE | +$3.07 | take profit (+152%) |
| 12-16 21:00 | 🛡️ | -$1.38 | stop loss (-61%) |

**Alert scorecard** (11687 FOMO alerts logged, 220 bought; 4220 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 10480 | -20% | -27% | 26% | +13% | -21% |
| 6 hours | 10187 | -35% | -54% | 19% | -26% | -35% |
| 24 hours | 9390 | +292% | -73% | 14% | -24% | +299% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4095 | -12% | -18% | 29% |
| 1 hour | Not trending | 6376 | -26% | -38% | 24% |
| 1 hour | Graduated | 8181 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2295 | -59% | -100% | 10% |
| 6 hours | Trending | 3986 | -29% | -43% | 20% |
| 6 hours | Not trending | 6192 | -39% | -63% | 18% |
| 6 hours | Graduated | 7927 | -26% | -40% | 22% |
| 6 hours | Still bonding | 2256 | -66% | -100% | 7% |
| 24 hours | Trending | 3690 | -34% | -66% | 15% |
| 24 hours | Not trending | 5691 | +504% | -79% | 13% |
| 24 hours | Graduated | 7228 | -31% | -62% | 16% |
| 24 hours | Still bonding | 2158 | +1375% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3764 | -8% | -15% | 31% |
| 1 hour | Not copycat | 6716 | -28% | -37% | 23% |
| 6 hours | Copycat | 3661 | -23% | -40% | 22% |
| 6 hours | Not copycat | 6526 | -42% | -65% | 17% |
| 24 hours | Copycat | 3294 | -31% | -68% | 12% |
| 24 hours | Not copycat | 6096 | +466% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4220 | -18% | -30% | +389% | -63% | -45% | -83% |
| skip: only … top traders still holding | 3393 | -42% | -64% | -53% | -79% | -53% | -87% |
| skip: top traders already selling | 3259 | -17% | -39% | -36% | -67% | +1114% | -82% |
| skip: coin is … min old | 2035 | -5% | -9% | -17% | -26% | -28% | -52% |
| skip: market cap $… outside range | 1167 | -5% | -2% | -11% | -8% | -12% | -17% |
| skip: liquidity only $… | 596 | -33% | -100% | -54% | -100% | -50% | -100% |
| skip: no DEX Screener price yet | 493 | - | - | - | - | - | - |
| skip: top traders only bought $… | 382 | -16% | -5% | -24% | -12% | -33% | -36% |
| skip: already holding it | 86 | +7% | -24% | -45% | -69% | -14% | -87% |
| skip: already up …% since the alert | 23 | -10% | -37% | -73% | -77% | -88% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
