# Paper-trading scoreboard

Updated 2026-12-18 20:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $21.95 (-78.1%) = cash $20.41 + open coins $1.54 (started $100.00)
- Closed trades: 244 | wins 65 | open 1
- Profit: -$77.59 | average win +$3.97 | average loss -$1.87
- Profit without the single best trade: -$90.23
- How trades ended: stop loss 177, take profit 63, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| nima | 12-18 20:35 | $2.00 | -23% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-17 23:50 | Worgl | +$2.49 | take profit (+129%) |
| 12-18 01:15 | edge | +$2.26 | take profit (+117%) |
| 12-18 02:00 | COGENT | -$1.40 | stop loss (-69%) |
| 12-18 03:30 | SINGULARITY | +$2.02 | take profit (+105%) |
| 12-18 05:30 | Zerocoin | -$1.15 | stop loss (-57%) |
| 12-18 06:35 | ANIME | -$0.98 | stop loss (-48%) |
| 12-18 15:50 | Milla | -$0.82 | stop loss (-40%) |
| 12-18 19:50 | OFF | -$1.04 | stop loss (-51%) |
| 12-18 20:25 | LYX | -$1.12 | stop loss (-55%) |
| 12-18 20:40 | BAWK | +$2.93 | take profit (+152%) |

**Alert scorecard** (13056 FOMO alerts logged, 245 bought; 4944 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 11776 | -21% | -28% | 25% | +8% | -22% |
| 6 hours | 11663 | -35% | -54% | 19% | -30% | -35% |
| 24 hours | 11199 | +240% | -73% | 14% | -27% | +246% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4543 | -13% | -18% | 28% |
| 1 hour | Not trending | 7224 | -27% | -39% | 24% |
| 1 hour | Graduated | 9143 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2629 | -59% | -100% | 10% |
| 6 hours | Trending | 4510 | -29% | -42% | 20% |
| 6 hours | Not trending | 7144 | -39% | -62% | 18% |
| 6 hours | Graduated | 9060 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2599 | -66% | -100% | 7% |
| 24 hours | Trending | 4333 | -32% | -65% | 15% |
| 24 hours | Not trending | 6857 | +412% | -78% | 13% |
| 24 hours | Graduated | 8685 | -30% | -61% | 16% |
| 24 hours | Still bonding | 2510 | +1175% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4080 | -10% | -17% | 30% |
| 1 hour | Not copycat | 7696 | -28% | -37% | 23% |
| 6 hours | Copycat | 4063 | -24% | -41% | 22% |
| 6 hours | Not copycat | 7600 | -41% | -63% | 18% |
| 24 hours | Copycat | 3924 | -33% | -67% | 12% |
| 24 hours | Not copycat | 7275 | +387% | -76% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 4944 | -18% | -30% | +329% | -62% | -44% | -79% |
| skip: only … top traders still holding | 3844 | -41% | -65% | -53% | -80% | -53% | -87% |
| skip: top traders already selling | 3644 | -18% | -40% | -37% | -67% | +922% | -82% |
| skip: coin is … min old | 2297 | -5% | -9% | -15% | -24% | -27% | -51% |
| skip: market cap $… outside range | 1234 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 677 | -38% | -100% | -55% | -100% | -21% | -100% |
| skip: no DEX Screener price yet | 528 | - | - | - | - | - | - |
| skip: top traders only bought $… | 434 | -18% | -6% | -22% | -12% | -30% | -36% |
| skip: already holding it | 92 | +5% | -27% | -43% | -60% | -20% | -87% |
| skip: already up …% since the alert | 25 | -12% | -37% | -70% | -76% | -84% | -92% |
| skip: bought it recently | 25 | -6% | -37% | -55% | -66% | -73% | -84% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
