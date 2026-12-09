# Paper-trading scoreboard

Updated 2026-12-09 23:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.22 (-58.8%) = cash $37.19 + open coins $4.03 (started $100.00)
- Closed trades: 114 | wins 27 | open 1
- Profit: -$60.31 | average win +$5.72 | average loss -$2.47
- Profit without the single best trade: -$72.95
- How trades ended: stop loss 86, take profit 27, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| MADDENGIFS | 12-09 17:50 | $2.50 | +62% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 07:10 | ₿ | -$1.41 | stop loss (-50%) |
| 12-09 08:20 | W&K | +$3.50 | take profit (+134%) |
| 12-09 08:20 | ASAMI | -$1.40 | stop loss (-52%) |
| 12-09 08:35 | ASAMI | -$1.31 | stop loss (-47%) |
| 12-09 08:55 | Gilbert | -$1.58 | stop loss (-58%) |
| 12-09 13:10 | Keyhole | -$1.12 | stop loss (-43%) |
| 12-09 19:10 | 401K | -$2.21 | stop loss (-88%) |
| 12-09 23:00 | CAT | +$3.32 | take profit (+147%) |
| 12-09 22:55 | ALT | -$1.48 | stop loss (-63%) |
| 12-09 23:05 | SPATE | -$1.02 | stop loss (-41%) |

**Alert scorecard** (5332 FOMO alerts logged, 115 bought; 1931 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4853 | -21% | -32% | 25% | +24% | -22% |
| 6 hours | 4723 | -36% | -56% | 19% | -36% | -36% |
| 24 hours | 4279 | -39% | -74% | 14% | -10% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1893 | -14% | -22% | 27% |
| 1 hour | Not trending | 2956 | -26% | -43% | 23% |
| 1 hour | Graduated | 3761 | -11% | -19% | 29% |
| 1 hour | Still bonding | 1088 | -57% | -100% | 9% |
| 6 hours | Trending | 1848 | -30% | -45% | 19% |
| 6 hours | Not trending | 2871 | -40% | -65% | 19% |
| 6 hours | Graduated | 3674 | -27% | -42% | 22% |
| 6 hours | Still bonding | 1045 | -68% | -100% | 7% |
| 24 hours | Trending | 1693 | -32% | -67% | 16% |
| 24 hours | Not trending | 2586 | -44% | -79% | 13% |
| 24 hours | Graduated | 3340 | -33% | -63% | 17% |
| 24 hours | Still bonding | 939 | -63% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1832 | -12% | -18% | 31% |
| 1 hour | Not copycat | 3021 | -27% | -43% | 21% |
| 6 hours | Copycat | 1791 | -25% | -41% | 24% |
| 6 hours | Not copycat | 2932 | -43% | -67% | 16% |
| 24 hours | Copycat | 1645 | -29% | -67% | 14% |
| 24 hours | Not copycat | 2634 | -46% | -79% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1931 | -20% | -35% | +893% | -70% | -59% | -86% |
| skip: only … top traders still holding | 1705 | -41% | -66% | -53% | -80% | -51% | -88% |
| skip: top traders already selling | 1442 | -25% | -43% | -41% | -69% | -49% | -82% |
| skip: coin is … min old | 931 | -6% | -10% | -15% | -25% | -25% | -52% |
| skip: market cap $… outside range | 460 | -4% | -1% | -5% | -3% | -14% | -12% |
| skip: liquidity only $… | 271 | -6% | -100% | -54% | -100% | -45% | -100% |
| skip: top traders only bought $… | 186 | -16% | -4% | -18% | -6% | -25% | -28% |
| skip: no DEX Screener price yet | 151 | - | - | - | - | - | - |
| skip: already holding it | 41 | +40% | -30% | -46% | -76% | +14% | -89% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -80% | -86% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
