# Paper-trading scoreboard

Updated 2026-12-07 10:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $54.03 (-46.0%) = cash $54.03 + open coins $0.00 (started $100.00)
- Closed trades: 76 | wins 18 | open 0
- Profit: -$45.97 | average win +$6.50 | average loss -$2.81
- Profit without the single best trade: -$58.61
- How trades ended: stop loss 58, take profit 18

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-06 17:15 | ELEPHANT | +$3.95 | take profit (+110%) |
| 12-06 18:50 | abcdef | -$2.34 | stop loss (-58%) |
| 12-06 19:10 | CAT | -$2.52 | stop loss (-65%) |
| 12-06 19:45 | SCUM | -$1.96 | stop loss (-52%) |
| 12-06 22:30 | Cockroach | -$2.42 | stop loss (-67%) |
| 12-06 23:35 | HUWZbuhu | +$4.37 | take profit (+132%) |
| 12-07 00:40 | 👍 | -$2.80 | stop loss (-75%) |
| 12-07 05:55 | Singularity | -$1.69 | stop loss (-47%) |
| 12-07 07:40 | GOON | -$1.41 | stop loss (-40%) |
| 12-07 09:55 | DOOM | -$1.55 | stop loss (-46%) |

**Alert scorecard** (3502 FOMO alerts logged, 76 bought; 1169 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 3217 | -17% | -31% | 25% | +43% | -18% |
| 6 hours | 3147 | -37% | -55% | 19% | -32% | -37% |
| 24 hours | 2619 | -42% | -73% | 12% | +9% | -44% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1251 | -14% | -22% | 27% |
| 1 hour | Not trending | 1966 | -19% | -39% | 24% |
| 1 hour | Graduated | 2534 | -9% | -18% | 29% |
| 1 hour | Still bonding | 683 | -45% | -100% | 11% |
| 6 hours | Trending | 1223 | -32% | -46% | 19% |
| 6 hours | Not trending | 1924 | -40% | -62% | 19% |
| 6 hours | Graduated | 2494 | -30% | -41% | 22% |
| 6 hours | Still bonding | 653 | -64% | -100% | 6% |
| 24 hours | Trending | 992 | -35% | -66% | 13% |
| 24 hours | Not trending | 1627 | -47% | -78% | 12% |
| 24 hours | Graduated | 2101 | -36% | -62% | 14% |
| 24 hours | Still bonding | 518 | -68% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1259 | -9% | -16% | 31% |
| 1 hour | Not copycat | 1958 | -22% | -44% | 21% |
| 6 hours | Copycat | 1233 | -29% | -37% | 23% |
| 6 hours | Not copycat | 1914 | -42% | -69% | 16% |
| 24 hours | Copycat | 1095 | -36% | -66% | 12% |
| 24 hours | Not copycat | 1524 | -47% | -79% | 13% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1169 | -20% | -36% | +1532% | -69% | -62% | -86% |
| skip: only … top traders still holding | 1117 | -38% | -66% | -54% | -80% | -56% | -88% |
| skip: top traders already selling | 901 | -24% | -44% | -47% | -70% | -60% | -80% |
| skip: coin is … min old | 630 | -5% | -10% | -15% | -26% | -25% | -53% |
| skip: market cap $… outside range | 353 | -4% | -2% | -4% | -4% | -22% | -16% |
| skip: liquidity only $… | 166 | +37% | -100% | -43% | -100% | -21% | -95% |
| skip: top traders only bought $… | 119 | -15% | -4% | -15% | -8% | -25% | -27% |
| skip: no DEX Screener price yet | 88 | - | - | - | - | - | - |
| skip: already holding it | 29 | +53% | -40% | -46% | -82% | +14% | -93% |
| skip: bought it recently | 10 | -1% | -42% | -55% | -76% | -88% | -92% |
| skip: already up …% since the alert | 7 | +12% | -66% | -82% | -87% | -92% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
