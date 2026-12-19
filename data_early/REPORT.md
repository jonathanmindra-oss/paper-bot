# Paper-trading scoreboard

Updated 2026-12-19 11:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $15.65 (-84.3%) = cash $15.65 + open coins $0.00 (started $100.00)
- Closed trades: 253 | wins 66 | open 0
- Profit: -$84.35 | average win +$3.96 | average loss -$1.85
- Profit without the single best trade: -$96.99
- How trades ended: stop loss 185, take profit 64, time limit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-18 20:40 | BAWK | +$2.93 | take profit (+152%) |
| 12-18 21:00 | nima | -$1.25 | stop loss (-62%) |
| 12-18 22:05 | SLOP | -$0.96 | stop loss (-47%) |
| 12-19 01:15 | Shonen | -$1.41 | stop loss (-70%) |
| 12-19 01:50 | RATTLE | -$1.83 | stop loss (-91%) |
| 12-19 05:55 | SANTA | -$1.02 | stop loss (-50%) |
| 12-19 07:25 | TOGI | +$3.75 | take profit (+193%) |
| 12-19 08:35 | Horse | -$1.17 | stop loss (-58%) |
| 12-19 09:05 | coal | -$1.83 | stop loss (-91%) |
| 12-19 09:50 | ADINROSS | -$1.04 | stop loss (-51%) |

**Alert scorecard** (13409 FOMO alerts logged, 253 bought; 5168 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 12111 | -22% | -28% | 25% | +8% | -22% |
| 6 hours | 12001 | -35% | -54% | 19% | -25% | -35% |
| 24 hours | 11598 | +231% | -72% | 14% | -24% | +236% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4664 | -13% | -18% | 28% |
| 1 hour | Not trending | 7438 | -27% | -39% | 23% |
| 1 hour | Graduated | 9393 | -11% | -16% | 30% |
| 1 hour | Still bonding | 2714 | -60% | -100% | 10% |
| 6 hours | Trending | 4637 | -29% | -42% | 20% |
| 6 hours | Not trending | 7355 | -39% | -63% | 18% |
| 6 hours | Graduated | 9323 | -26% | -39% | 22% |
| 6 hours | Still bonding | 2674 | -66% | -100% | 7% |
| 24 hours | Trending | 4486 | -31% | -65% | 16% |
| 24 hours | Not trending | 7103 | +397% | -77% | 13% |
| 24 hours | Graduated | 9006 | -30% | -61% | 16% |
| 24 hours | Still bonding | 2588 | +1138% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4191 | -10% | -17% | 30% |
| 1 hour | Not copycat | 7920 | -28% | -37% | 23% |
| 6 hours | Copycat | 4153 | -24% | -41% | 22% |
| 6 hours | Not copycat | 7848 | -41% | -63% | 18% |
| 24 hours | Copycat | 4043 | -33% | -67% | 12% |
| 24 hours | Not copycat | 7555 | +372% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5168 | -18% | -29% | +311% | -61% | -44% | -80% |
| skip: only … top traders still holding | 3984 | -41% | -64% | -52% | -80% | -54% | -87% |
| skip: top traders already selling | 3734 | -19% | -40% | -37% | -67% | +890% | -82% |
| skip: coin is … min old | 2350 | -5% | -9% | -15% | -24% | -27% | -49% |
| skip: market cap $… outside range | 1241 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 711 | -38% | -100% | -55% | -100% | -20% | -100% |
| skip: no DEX Screener price yet | 536 | - | - | - | - | - | - |
| skip: top traders only bought $… | 444 | -17% | -6% | -22% | -12% | -27% | -36% |
| skip: already holding it | 94 | +4% | -29% | -44% | -63% | -19% | -87% |
| skip: already up …% since the alert | 26 | -15% | -37% | -69% | -76% | -84% | -92% |
| skip: bought it recently | 25 | -1% | -34% | -45% | -63% | -66% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 3 | -57% | -53% | -70% | -67% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
