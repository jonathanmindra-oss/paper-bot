# Paper-trading scoreboard

Updated 2026-12-06 00:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $56.16 (-43.8%) = cash $56.16 + open coins $0.00 (started $100.00)
- Closed trades: 59 | wins 13 | open 0
- Profit: -$43.84 | average win +$7.34 | average loss -$3.03
- Profit without the single best trade: -$56.48
- How trades ended: stop loss 46, take profit 13

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-05 18:35 | Quanticular | -$1.86 | stop loss (-44%) |
| 12-05 18:45 | LAURA | -$2.17 | stop loss (-53%) |
| 12-05 19:00 | pode | +$4.94 | take profit (+132%) |
| 12-05 19:20 | BOTTOM | -$2.72 | stop loss (-64%) |
| 12-05 20:10 | AK6vLEkw | -$1.85 | stop loss (-45%) |
| 12-05 20:20 | Realcoin | -$2.08 | stop loss (-52%) |
| 12-05 20:40 | DIC | -$2.06 | stop loss (-54%) |
| 12-05 22:45 | worth | -$1.79 | stop loss (-48%) |
| 12-05 23:10 | POLYBEAR | -$1.48 | stop loss (-40%) |
| 12-05 23:35 | INU | -$1.56 | stop loss (-44%) |

**Alert scorecard** (2641 FOMO alerts logged, 59 bought; 814 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 2426 | -15% | -29% | 26% | +48% | -16% |
| 6 hours | 2238 | -36% | -51% | 20% | -21% | -36% |
| 24 hours | 1591 | -33% | -70% | 14% | +48% | -35% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 924 | -15% | -23% | 26% |
| 1 hour | Not trending | 1502 | -15% | -36% | 25% |
| 1 hour | Graduated | 1945 | -10% | -18% | 29% |
| 1 hour | Still bonding | 481 | -37% | -100% | 11% |
| 6 hours | Trending | 862 | -36% | -44% | 18% |
| 6 hours | Not trending | 1376 | -36% | -56% | 21% |
| 6 hours | Graduated | 1796 | -29% | -37% | 23% |
| 6 hours | Still bonding | 442 | -64% | -100% | 6% |
| 24 hours | Trending | 640 | -26% | -65% | 15% |
| 24 hours | Not trending | 951 | -38% | -73% | 13% |
| 24 hours | Graduated | 1287 | -27% | -58% | 16% |
| 24 hours | Still bonding | 304 | -58% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1058 | -12% | -17% | 30% |
| 1 hour | Not copycat | 1368 | -17% | -44% | 22% |
| 6 hours | Copycat | 996 | -30% | -35% | 24% |
| 6 hours | Not copycat | 1242 | -41% | -66% | 17% |
| 24 hours | Copycat | 703 | -26% | -63% | 13% |
| 24 hours | Not copycat | 888 | -38% | -77% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 832 | -41% | -67% | -57% | -79% | -43% | -87% |
| skip: under … FOMO traders | 814 | -13% | -30% | +2352% | -66% | -62% | -85% |
| skip: top traders already selling | 665 | -22% | -39% | -46% | -64% | -63% | -83% |
| skip: coin is … min old | 488 | -6% | -9% | -15% | -22% | -10% | -51% |
| skip: market cap $… outside range | 287 | -6% | -3% | -5% | -4% | -20% | -14% |
| skip: liquidity only $… | 125 | +79% | -100% | -24% | -100% | +10% | -95% |
| skip: top traders only bought $… | 93 | -15% | -4% | -19% | -11% | -28% | -24% |
| skip: no DEX Screener price yet | 51 | - | - | - | - | - | - |
| skip: already holding it | 23 | +47% | -40% | -42% | -84% | +46% | -95% |
| skip: bought it recently | 7 | -40% | -44% | -66% | -66% | -95% | -94% |
| skip: big-name copycat (…) | 6 | -65% | -67% | -90% | -91% | -95% | -96% |
| skip: already up …% since the alert | 5 | +31% | -66% | -79% | -79% | -91% | -91% |

## Coinbase trend rules

- Not started yet.
