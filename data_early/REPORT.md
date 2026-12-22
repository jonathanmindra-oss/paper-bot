# Paper-trading scoreboard

Updated 2026-12-22 16:00 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $10.15 (-89.8%) = cash $4.17 + open coins $5.98 (started $100.00)
- Closed trades: 316 | wins 81 | open 3
- Profit: -$89.83 | average win +$3.87 | average loss -$1.72
- Profit without the single best trade: -$102.47
- How trades ended: stop loss 233, take profit 79, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PS2 | 12-22 15:05 | $2.00 | +26% |
| RATS | 12-22 15:55 | $2.00 | -12% |
| GNCE | 12-22 15:55 | $2.00 | -13% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 05:35 | jesus | -$0.84 | stop loss (-41%) |
| 12-22 05:10 | Light | -$0.96 | stop loss (-47%) |
| 12-22 05:45 | SOLT | +$2.17 | take profit (+113%) |
| 12-22 06:15 | RYOSHI | +$2.34 | take profit (+121%) |
| 12-22 14:10 | oli | -$0.89 | stop loss (-44%) |
| 12-22 07:50 | auracat | +$2.05 | take profit (+106%) |
| 12-22 09:10 | うみ | -$0.88 | stop loss (-43%) |
| 12-22 13:10 | ROOT | -$0.94 | stop loss (-46%) |
| 12-22 14:15 | CREW | -$0.86 | stop loss (-42%) |
| 12-22 15:05 | PI | -$1.64 | stop loss (-82%) |

**Alert scorecard** (16247 FOMO alerts logged, 319 bought; 6466 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 14696 | -20% | -28% | 26% | +5% | -21% |
| 6 hours | 14531 | +0% | -53% | 19% | -14% | +0% |
| 24 hours | 13728 | +190% | -73% | 14% | -16% | +195% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5707 | -10% | -18% | 29% |
| 1 hour | Not trending | 8966 | -27% | -39% | 24% |
| 1 hour | Graduated | 11436 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3256 | -57% | -100% | 10% |
| 6 hours | Trending | 5641 | -26% | -41% | 21% |
| 6 hours | Not trending | 8867 | +16% | -62% | 18% |
| 6 hours | Graduated | 11308 | +19% | -37% | 23% |
| 6 hours | Still bonding | 3219 | -66% | -100% | 8% |
| 24 hours | Trending | 5323 | -27% | -65% | 17% |
| 24 hours | Not trending | 8390 | +328% | -78% | 13% |
| 24 hours | Graduated | 10652 | -28% | -61% | 17% |
| 24 hours | Still bonding | 3072 | +947% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4750 | -11% | -17% | 30% |
| 1 hour | Not copycat | 9946 | -25% | -35% | 24% |
| 6 hours | Copycat | 4682 | -24% | -41% | 22% |
| 6 hours | Not copycat | 9849 | +12% | -60% | 18% |
| 24 hours | Copycat | 4534 | -34% | -68% | 12% |
| 24 hours | Not copycat | 9194 | +301% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6466 | -16% | -28% | +246% | -58% | -37% | -76% |
| skip: only … top traders still holding | 4800 | -40% | -62% | -52% | -79% | -54% | -86% |
| skip: top traders already selling | 4523 | -16% | -39% | -35% | -67% | +765% | -82% |
| skip: coin is … min old | 2990 | -3% | -8% | -12% | -22% | -24% | -48% |
| skip: market cap $… outside range | 1388 | -5% | -2% | +342% | -8% | -16% | -24% |
| skip: liquidity only $… | 871 | -41% | -100% | -57% | -100% | -28% | -100% |
| skip: no DEX Screener price yet | 611 | - | - | - | - | - | - |
| skip: top traders only bought $… | 543 | -19% | -6% | -22% | -13% | -31% | -40% |
| skip: already holding it | 128 | +1% | -33% | -22% | -58% | +3% | -85% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
