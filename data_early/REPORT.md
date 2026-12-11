# Paper-trading scoreboard

Updated 2026-12-11 18:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $36.79 (-63.2%) = cash $31.41 + open coins $5.38 (started $100.00)
- Closed trades: 143 | wins 35 | open 2
- Profit: -$63.68 | average win +$5.13 | average loss -$2.25
- Profit without the single best trade: -$76.32
- How trades ended: stop loss 107, take profit 35, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | +19% |
| Rent | 12-11 18:30 | $2.18 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 23:05 | PIXIE | +$2.72 | take profit (+123%) |
| 12-10 22:35 | billy | -$1.00 | stop loss (-42%) |
| 12-10 22:55 | 5TPuT3xi | -$0.98 | stop loss (-43%) |
| 12-10 23:45 | 3RD | -$1.31 | stop loss (-55%) |
| 12-11 00:35 | BDY | -$1.04 | stop loss (-45%) |
| 12-11 00:50 | VOICES | -$1.25 | stop loss (-54%) |
| 12-11 03:35 | Sasha | +$2.12 | take profit (+104%) |
| 12-11 05:05 | keith | -$1.01 | stop loss (-44%) |
| 12-11 13:50 | LIMINAL | -$1.31 | stop loss (-59%) |
| 12-11 17:00 | BfYb7sdw | +$2.17 | take profit (+110%) |

**Alert scorecard** (7024 FOMO alerts logged, 145 bought; 2590 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 6431 | -21% | -30% | 26% | +20% | -22% |
| 6 hours | 6240 | -36% | -55% | 19% | -33% | -36% |
| 24 hours | 5553 | -38% | -75% | 14% | -16% | -39% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2560 | -13% | -21% | 28% |
| 1 hour | Not trending | 3867 | -26% | -41% | 24% |
| 1 hour | Graduated | 4979 | -11% | -17% | 30% |
| 1 hour | Still bonding | 1448 | -55% | -100% | 10% |
| 6 hours | Trending | 2477 | -30% | -45% | 20% |
| 6 hours | Not trending | 3759 | -40% | -64% | 18% |
| 6 hours | Graduated | 4839 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1397 | -64% | -100% | 8% |
| 24 hours | Trending | 2173 | -30% | -67% | 15% |
| 24 hours | Not trending | 3376 | -43% | -79% | 13% |
| 24 hours | Graduated | 4285 | -30% | -63% | 16% |
| 24 hours | Still bonding | 1264 | -65% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2420 | -10% | -17% | 32% |
| 1 hour | Not copycat | 4011 | -28% | -41% | 22% |
| 6 hours | Copycat | 2340 | -26% | -42% | 24% |
| 6 hours | Not copycat | 3900 | -42% | -65% | 16% |
| 24 hours | Copycat | 2043 | -23% | -69% | 15% |
| 24 hours | Not copycat | 3510 | -47% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2590 | -19% | -32% | +650% | -67% | -43% | -86% |
| skip: only … top traders still holding | 2173 | -39% | -66% | -53% | -79% | -48% | -88% |
| skip: top traders already selling | 1973 | -24% | -41% | -41% | -68% | -50% | -82% |
| skip: coin is … min old | 1221 | -5% | -9% | -15% | -25% | -19% | -51% |
| skip: market cap $… outside range | 617 | -4% | -1% | -8% | -6% | -17% | -13% |
| skip: liquidity only $… | 372 | -18% | -100% | -42% | -100% | -41% | -100% |
| skip: top traders only bought $… | 250 | -20% | -5% | -21% | -7% | -27% | -27% |
| skip: no DEX Screener price yet | 184 | - | - | - | - | - | - |
| skip: already holding it | 50 | +30% | -36% | -45% | -76% | +2% | -89% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 15 | -15% | -51% | -77% | -80% | -87% | -91% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -89% | -90% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
