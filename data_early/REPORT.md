# Paper-trading scoreboard

Updated 2026-12-16 18:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $36.00 (-64.0%) = cash $28.67 + open coins $7.33 (started $100.00)
- Closed trades: 212 | wins 58 | open 2
- Profit: -$65.13 | average win +$4.17 | average loss -$1.99
- Profit without the single best trade: -$77.77
- How trades ended: stop loss 153, take profit 57, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| ISO | 12-15 17:30 | $3.18 | +11% |
| ODALL | 12-15 21:10 | $3.02 | +28% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-16 01:15 | ANIMAKER | -$1.58 | stop loss (-55%) |
| 12-16 02:25 | MIMI | -$2.45 | stop loss (-92%) |
| 12-16 04:30 | WET | -$1.53 | stop loss (-60%) |
| 12-16 07:05 | Miipʉvʉchi | +$2.38 | take profit (+102%) |
| 12-16 07:25 | YAPP | -$1.18 | stop loss (-45%) |
| 12-16 13:00 | TITS | -$1.50 | stop loss (-59%) |
| 12-16 12:45 | SALARY | -$1.30 | stop loss (-51%) |
| 12-16 13:55 | AGENQ | -$1.26 | stop loss (-53%) |
| 12-16 15:35 | BLOCKFLY | -$1.04 | stop loss (-45%) |
| 12-16 16:00 | RiskOn | -$1.71 | stop loss (-78%) |

**Alert scorecard** (11425 FOMO alerts logged, 214 bought; 4146 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 10231 | -21% | -28% | 26% | +13% | -21% |
| 6 hours | 9959 | -35% | -55% | 19% | -25% | -35% |
| 24 hours | 9161 | +299% | -74% | 14% | -30% | +306% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3998 | -12% | -18% | 29% |
| 1 hour | Not trending | 6224 | -27% | -38% | 24% |
| 1 hour | Graduated | 7967 | -9% | -16% | 30% |
| 1 hour | Still bonding | 2260 | -60% | -100% | 10% |
| 6 hours | Trending | 3910 | -29% | -43% | 20% |
| 6 hours | Not trending | 6040 | -39% | -64% | 18% |
| 6 hours | Graduated | 7720 | -26% | -40% | 22% |
| 6 hours | Still bonding | 2235 | -66% | -100% | 7% |
| 24 hours | Trending | 3594 | -37% | -66% | 15% |
| 24 hours | Not trending | 5558 | +516% | -79% | 13% |
| 24 hours | Graduated | 7040 | -33% | -62% | 16% |
| 24 hours | Still bonding | 2117 | +1403% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3680 | -7% | -15% | 31% |
| 1 hour | Not copycat | 6551 | -28% | -38% | 23% |
| 6 hours | Copycat | 3568 | -22% | -40% | 23% |
| 6 hours | Not copycat | 6391 | -42% | -65% | 17% |
| 24 hours | Copycat | 3194 | -34% | -69% | 12% |
| 24 hours | Not copycat | 5967 | +477% | -77% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4146 | -18% | -31% | +397% | -65% | -45% | -83% |
| skip: only … top traders still holding | 3339 | -42% | -64% | -52% | -79% | -54% | -87% |
| skip: top traders already selling | 3199 | -16% | -39% | -36% | -68% | +1146% | -82% |
| skip: coin is … min old | 1959 | -5% | -9% | -17% | -26% | -28% | -52% |
| skip: market cap $… outside range | 1144 | -5% | -2% | -10% | -7% | -11% | -16% |
| skip: liquidity only $… | 566 | -35% | -100% | -54% | -100% | -52% | -100% |
| skip: no DEX Screener price yet | 491 | - | - | - | - | - | - |
| skip: top traders only bought $… | 377 | -22% | -6% | -24% | -11% | -32% | -36% |
| skip: already holding it | 80 | +10% | -24% | -44% | -67% | -16% | -88% |
| skip: already up …% since the alert | 23 | -10% | -37% | -73% | -79% | -88% | -93% |
| skip: bought it recently | 22 | -21% | -42% | -58% | -68% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | - | - |

## Coinbase trend rules

- Not started yet.
