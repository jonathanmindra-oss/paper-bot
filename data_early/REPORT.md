# Paper-trading scoreboard

Updated 2026-12-09 22:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $40.51 (-59.5%) = cash $31.71 + open coins $8.80 (started $100.00)
- Closed trades: 111 | wins 26 | open 3
- Profit: -$61.13 | average win +$5.81 | average loss -$2.50
- Profit without the single best trade: -$73.77
- How trades ended: stop loss 84, take profit 26, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| MADDENGIFS | 12-09 17:50 | $2.50 | +47% |
| CAT | 12-09 22:40 | $2.33 | +23% |
| ALT | 12-09 22:50 | $2.33 | -1% |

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

**Alert scorecard** (5318 FOMO alerts logged, 114 bought; 1931 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4832 | -21% | -32% | 25% | +24% | -22% |
| 6 hours | 4712 | -36% | -56% | 19% | -36% | -36% |
| 24 hours | 4266 | -39% | -74% | 14% | -10% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1884 | -14% | -22% | 27% |
| 1 hour | Not trending | 2944 | -26% | -43% | 23% |
| 1 hour | Graduated | 3747 | -11% | -19% | 29% |
| 1 hour | Still bonding | 1081 | -57% | -100% | 9% |
| 6 hours | Trending | 1844 | -30% | -45% | 20% |
| 6 hours | Not trending | 2864 | -40% | -65% | 19% |
| 6 hours | Graduated | 3667 | -27% | -42% | 22% |
| 6 hours | Still bonding | 1041 | -68% | -100% | 6% |
| 24 hours | Trending | 1685 | -32% | -66% | 16% |
| 24 hours | Not trending | 2581 | -44% | -79% | 13% |
| 24 hours | Graduated | 3329 | -33% | -63% | 17% |
| 24 hours | Still bonding | 937 | -63% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1821 | -11% | -18% | 31% |
| 1 hour | Not copycat | 3011 | -27% | -43% | 21% |
| 6 hours | Copycat | 1783 | -24% | -41% | 24% |
| 6 hours | Not copycat | 2929 | -43% | -67% | 16% |
| 24 hours | Copycat | 1637 | -29% | -67% | 14% |
| 24 hours | Not copycat | 2629 | -46% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1931 | -20% | -35% | +895% | -70% | -59% | -86% |
| skip: only … top traders still holding | 1701 | -41% | -66% | -53% | -80% | -51% | -88% |
| skip: top traders already selling | 1437 | -24% | -43% | -40% | -69% | -49% | -82% |
| skip: coin is … min old | 930 | -6% | -10% | -15% | -25% | -26% | -52% |
| skip: market cap $… outside range | 459 | -4% | -2% | -5% | -3% | -14% | -12% |
| skip: liquidity only $… | 269 | -6% | -100% | -54% | -100% | -45% | -100% |
| skip: top traders only bought $… | 186 | -17% | -4% | -18% | -6% | -25% | -30% |
| skip: no DEX Screener price yet | 151 | - | - | - | - | - | - |
| skip: already holding it | 41 | +40% | -30% | -46% | -76% | +14% | -89% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -80% | -86% | -91% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
