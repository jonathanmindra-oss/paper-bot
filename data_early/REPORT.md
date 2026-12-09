# Paper-trading scoreboard

Updated 2026-12-09 22:10 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $40.36 (-59.6%) = cash $36.37 + open coins $3.99 (started $100.00)
- Closed trades: 111 | wins 26 | open 1
- Profit: -$61.13 | average win +$5.81 | average loss -$2.50
- Profit without the single best trade: -$73.77
- How trades ended: stop loss 84, take profit 26, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| MADDENGIFS | 12-09 17:50 | $2.50 | +60% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 05:45 | cpRAGK3Y | -$1.64 | stop loss (-52%) |
| 12-09 06:25 | LDR | -$1.83 | stop loss (-60%) |
| 12-09 06:55 | ®️ | -$1.56 | stop loss (-53%) |
| 12-09 07:10 | ₿ | -$1.41 | stop loss (-50%) |
| 12-09 08:20 | W&K | +$3.50 | take profit (+134%) |
| 12-09 08:20 | ASAMI | -$1.40 | stop loss (-52%) |
| 12-09 08:35 | ASAMI | -$1.31 | stop loss (-47%) |
| 12-09 08:55 | Gilbert | -$1.58 | stop loss (-58%) |
| 12-09 13:10 | Keyhole | -$1.12 | stop loss (-43%) |
| 12-09 19:10 | 401K | -$2.21 | stop loss (-88%) |

**Alert scorecard** (5287 FOMO alerts logged, 112 bought; 1924 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4810 | -21% | -32% | 25% | +24% | -22% |
| 6 hours | 4682 | -36% | -56% | 19% | -36% | -36% |
| 24 hours | 4250 | -39% | -74% | 14% | -10% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1877 | -14% | -22% | 27% |
| 1 hour | Not trending | 2929 | -26% | -42% | 23% |
| 1 hour | Graduated | 3734 | -11% | -19% | 29% |
| 1 hour | Still bonding | 1072 | -56% | -100% | 9% |
| 6 hours | Trending | 1834 | -30% | -45% | 20% |
| 6 hours | Not trending | 2848 | -40% | -65% | 18% |
| 6 hours | Graduated | 3647 | -27% | -41% | 23% |
| 6 hours | Still bonding | 1035 | -68% | -100% | 6% |
| 24 hours | Trending | 1678 | -32% | -66% | 16% |
| 24 hours | Not trending | 2572 | -44% | -79% | 13% |
| 24 hours | Graduated | 3316 | -33% | -63% | 17% |
| 24 hours | Still bonding | 934 | -63% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1814 | -11% | -18% | 31% |
| 1 hour | Not copycat | 2996 | -27% | -43% | 21% |
| 6 hours | Copycat | 1770 | -25% | -40% | 24% |
| 6 hours | Not copycat | 2912 | -43% | -67% | 16% |
| 24 hours | Copycat | 1633 | -29% | -66% | 14% |
| 24 hours | Not copycat | 2617 | -46% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1924 | -20% | -35% | +902% | -70% | -59% | -86% |
| skip: only … top traders still holding | 1693 | -41% | -66% | -53% | -80% | -51% | -88% |
| skip: top traders already selling | 1428 | -24% | -43% | -40% | -69% | -48% | -82% |
| skip: coin is … min old | 927 | -7% | -10% | -16% | -26% | -26% | -52% |
| skip: market cap $… outside range | 453 | -4% | -2% | -5% | -3% | -14% | -12% |
| skip: liquidity only $… | 268 | -6% | -100% | -54% | -100% | -44% | -100% |
| skip: top traders only bought $… | 186 | -17% | -4% | -18% | -8% | -25% | -30% |
| skip: no DEX Screener price yet | 150 | - | - | - | - | - | - |
| skip: already holding it | 40 | +40% | -30% | -46% | -76% | +14% | -89% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -80% | -86% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
