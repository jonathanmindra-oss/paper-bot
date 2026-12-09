# Paper-trading scoreboard

Updated 2026-12-09 15:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $40.96 (-59.0%) = cash $38.27 + open coins $2.69 (started $100.00)
- Closed trades: 109 | wins 26 | open 1
- Profit: -$58.26 | average win +$5.81 | average loss -$2.52
- Profit without the single best trade: -$70.90
- How trades ended: stop loss 83, take profit 26

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -22% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-09 03:20 | GIRO | -$1.43 | stop loss (-44%) |
| 12-09 05:45 | cpRAGK3Y | -$1.64 | stop loss (-52%) |
| 12-09 06:25 | LDR | -$1.83 | stop loss (-60%) |
| 12-09 06:55 | ®️ | -$1.56 | stop loss (-53%) |
| 12-09 07:10 | ₿ | -$1.41 | stop loss (-50%) |
| 12-09 08:20 | W&K | +$3.50 | take profit (+134%) |
| 12-09 08:20 | ASAMI | -$1.40 | stop loss (-52%) |
| 12-09 08:35 | ASAMI | -$1.31 | stop loss (-47%) |
| 12-09 08:55 | Gilbert | -$1.58 | stop loss (-58%) |
| 12-09 13:10 | Keyhole | -$1.12 | stop loss (-43%) |

**Alert scorecard** (5068 FOMO alerts logged, 110 bought; 1829 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4646 | -21% | -32% | 25% | +25% | -22% |
| 6 hours | 4564 | -37% | -57% | 19% | -36% | -37% |
| 24 hours | 4045 | -39% | -75% | 14% | -6% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1818 | -13% | -22% | 28% |
| 1 hour | Not trending | 2828 | -25% | -44% | 23% |
| 1 hour | Graduated | 3615 | -11% | -19% | 29% |
| 1 hour | Still bonding | 1031 | -55% | -100% | 10% |
| 6 hours | Trending | 1790 | -32% | -46% | 19% |
| 6 hours | Not trending | 2774 | -40% | -65% | 18% |
| 6 hours | Graduated | 3557 | -29% | -42% | 22% |
| 6 hours | Still bonding | 1007 | -67% | -100% | 6% |
| 24 hours | Trending | 1594 | -31% | -67% | 16% |
| 24 hours | Not trending | 2451 | -44% | -79% | 13% |
| 24 hours | Graduated | 3149 | -32% | -63% | 16% |
| 24 hours | Still bonding | 896 | -63% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1761 | -11% | -18% | 31% |
| 1 hour | Not copycat | 2885 | -27% | -44% | 21% |
| 6 hours | Copycat | 1738 | -27% | -41% | 24% |
| 6 hours | Not copycat | 2826 | -43% | -68% | 16% |
| 24 hours | Copycat | 1577 | -29% | -67% | 14% |
| 24 hours | Not copycat | 2468 | -45% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1829 | -19% | -33% | +936% | -69% | -59% | -86% |
| skip: only … top traders still holding | 1607 | -41% | -67% | -54% | -80% | -51% | -88% |
| skip: top traders already selling | 1376 | -24% | -43% | -41% | -70% | -49% | -83% |
| skip: coin is … min old | 908 | -6% | -10% | -17% | -26% | -25% | -53% |
| skip: market cap $… outside range | 432 | -4% | -1% | -5% | -3% | -13% | -12% |
| skip: liquidity only $… | 259 | -4% | -100% | -52% | -100% | -40% | -100% |
| skip: top traders only bought $… | 172 | -17% | -4% | -19% | -8% | -25% | -30% |
| skip: no DEX Screener price yet | 135 | - | - | - | - | - | - |
| skip: already holding it | 39 | +43% | -23% | -46% | -76% | +16% | -89% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -80% | -92% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
