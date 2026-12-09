# Paper-trading scoreboard

Updated 2026-12-09 17:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.12 (-58.9%) = cash $38.27 + open coins $2.85 (started $100.00)
- Closed trades: 109 | wins 26 | open 1
- Profit: -$58.26 | average win +$5.81 | average loss -$2.52
- Profit without the single best trade: -$70.90
- How trades ended: stop loss 83, take profit 26

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -17% |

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

**Alert scorecard** (5134 FOMO alerts logged, 110 bought; 1856 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4696 | -21% | -32% | 25% | +25% | -22% |
| 6 hours | 4596 | -37% | -57% | 19% | -36% | -37% |
| 24 hours | 4094 | -39% | -74% | 14% | -8% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1837 | -14% | -22% | 27% |
| 1 hour | Not trending | 2855 | -25% | -43% | 23% |
| 1 hour | Graduated | 3655 | -11% | -19% | 29% |
| 1 hour | Still bonding | 1037 | -56% | -100% | 9% |
| 6 hours | Trending | 1802 | -32% | -45% | 19% |
| 6 hours | Not trending | 2794 | -41% | -66% | 18% |
| 6 hours | Graduated | 3577 | -29% | -42% | 22% |
| 6 hours | Still bonding | 1019 | -67% | -100% | 6% |
| 24 hours | Trending | 1608 | -31% | -66% | 16% |
| 24 hours | Not trending | 2486 | -44% | -79% | 13% |
| 24 hours | Graduated | 3183 | -32% | -62% | 17% |
| 24 hours | Still bonding | 911 | -63% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1774 | -11% | -18% | 31% |
| 1 hour | Not copycat | 2922 | -27% | -44% | 21% |
| 6 hours | Copycat | 1742 | -27% | -41% | 24% |
| 6 hours | Not copycat | 2854 | -43% | -68% | 16% |
| 24 hours | Copycat | 1592 | -28% | -66% | 14% |
| 24 hours | Not copycat | 2502 | -45% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1856 | -20% | -35% | +930% | -69% | -59% | -86% |
| skip: only … top traders still holding | 1624 | -41% | -67% | -54% | -80% | -51% | -88% |
| skip: top traders already selling | 1398 | -24% | -43% | -41% | -69% | -48% | -82% |
| skip: coin is … min old | 921 | -7% | -10% | -17% | -26% | -25% | -53% |
| skip: market cap $… outside range | 435 | -4% | -2% | -5% | -3% | -13% | -12% |
| skip: liquidity only $… | 260 | -4% | -100% | -53% | -100% | -42% | -100% |
| skip: top traders only bought $… | 180 | -18% | -4% | -19% | -8% | -26% | -30% |
| skip: no DEX Screener price yet | 137 | - | - | - | - | - | - |
| skip: already holding it | 39 | +43% | -23% | -46% | -76% | +16% | -89% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -80% | -92% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
