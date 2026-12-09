# Paper-trading scoreboard

Updated 2026-12-09 13:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $42.23 (-57.8%) = cash $36.82 + open coins $5.41 (started $100.00)
- Closed trades: 108 | wins 26 | open 2
- Profit: -$57.14 | average win +$5.81 | average loss -$2.54
- Profit without the single best trade: -$69.78
- How trades ended: stop loss 82, take profit 26

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| TECH | 12-07 19:40 | $3.47 | -10% |
| Keyhole | 12-09 12:55 | $2.57 | -11% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-08 20:25 | INU | +$2.90 | take profit (+100%) |
| 12-09 03:20 | GIRO | -$1.43 | stop loss (-44%) |
| 12-09 05:45 | cpRAGK3Y | -$1.64 | stop loss (-52%) |
| 12-09 06:25 | LDR | -$1.83 | stop loss (-60%) |
| 12-09 06:55 | ®️ | -$1.56 | stop loss (-53%) |
| 12-09 07:10 | ₿ | -$1.41 | stop loss (-50%) |
| 12-09 08:20 | W&K | +$3.50 | take profit (+134%) |
| 12-09 08:20 | ASAMI | -$1.40 | stop loss (-52%) |
| 12-09 08:35 | ASAMI | -$1.31 | stop loss (-47%) |
| 12-09 08:55 | Gilbert | -$1.58 | stop loss (-58%) |

**Alert scorecard** (5007 FOMO alerts logged, 110 bought; 1790 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 4599 | -21% | -32% | 25% | +25% | -22% |
| 6 hours | 4500 | -37% | -56% | 19% | -35% | -37% |
| 24 hours | 4017 | -39% | -75% | 14% | -6% | -40% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 1804 | -14% | -22% | 27% |
| 1 hour | Not trending | 2795 | -25% | -44% | 23% |
| 1 hour | Graduated | 3579 | -11% | -20% | 29% |
| 1 hour | Still bonding | 1020 | -55% | -100% | 10% |
| 6 hours | Trending | 1775 | -32% | -45% | 19% |
| 6 hours | Not trending | 2725 | -40% | -65% | 18% |
| 6 hours | Graduated | 3514 | -29% | -42% | 22% |
| 6 hours | Still bonding | 986 | -67% | -100% | 6% |
| 24 hours | Trending | 1588 | -31% | -67% | 16% |
| 24 hours | Not trending | 2429 | -44% | -79% | 13% |
| 24 hours | Graduated | 3138 | -32% | -63% | 16% |
| 24 hours | Still bonding | 879 | -63% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1742 | -11% | -18% | 31% |
| 1 hour | Not copycat | 2857 | -27% | -45% | 21% |
| 6 hours | Copycat | 1708 | -27% | -40% | 24% |
| 6 hours | Not copycat | 2792 | -43% | -68% | 16% |
| 24 hours | Copycat | 1573 | -29% | -67% | 14% |
| 24 hours | Not copycat | 2444 | -45% | -80% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 1790 | -20% | -33% | +943% | -69% | -59% | -87% |
| skip: only … top traders still holding | 1586 | -41% | -68% | -54% | -80% | -51% | -88% |
| skip: top traders already selling | 1370 | -24% | -43% | -41% | -70% | -49% | -83% |
| skip: coin is … min old | 888 | -6% | -10% | -17% | -26% | -25% | -53% |
| skip: market cap $… outside range | 426 | -4% | -2% | -5% | -3% | -14% | -12% |
| skip: liquidity only $… | 257 | -3% | -100% | -52% | -100% | -41% | -100% |
| skip: top traders only bought $… | 166 | -19% | -4% | -19% | -8% | -25% | -32% |
| skip: no DEX Screener price yet | 135 | - | - | - | - | - | - |
| skip: already holding it | 39 | +43% | -23% | -45% | -76% | +16% | -89% |
| skip: bought it recently | 13 | -10% | -44% | -57% | -68% | -80% | -89% |
| skip: already up …% since the alert | 11 | -2% | -51% | -75% | -80% | -92% | -93% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
