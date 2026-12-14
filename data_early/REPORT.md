# Paper-trading scoreboard

Updated 2026-12-14 01:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $25.17 (-74.8%) = cash $23.20 + open coins $1.97 (started $100.00)
- Closed trades: 172 | wins 43 | open 1
- Profit: -$74.80 | average win +$4.57 | average loss -$2.10
- Profit without the single best trade: -$87.44
- How trades ended: stop loss 128, take profit 42, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Calypshit | 12-14 01:40 | $2.00 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-13 02:35 | Bankpocalypse | -$1.09 | stop loss (-53%) |
| 12-13 09:35 | Floor | -$0.84 | stop loss (-41%) |
| 12-13 10:40 | Linda | -$0.87 | stop loss (-42%) |
| 12-13 10:50 | BOUNCER | +$2.68 | take profit (+139%) |
| 12-13 12:50 | STAY | -$1.73 | stop loss (-86%) |
| 12-13 14:20 | FUCKOFF | -$1.29 | stop loss (-64%) |
| 12-13 13:50 | PUMEGLE | -$1.02 | stop loss (-50%) |
| 12-13 20:45 | STARKY | -$1.30 | stop loss (-64%) |
| 12-13 23:55 | LIVING | -$0.85 | stop loss (-41%) |
| 12-13 23:35 | Accord | -$1.62 | stop loss (-80%) |

**Alert scorecard** (8940 FOMO alerts logged, 173 bought; 3324 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8035 | -22% | -30% | 26% | +12% | -23% |
| 6 hours | 7817 | -37% | -56% | 19% | -31% | -37% |
| 24 hours | 7379 | -42% | -74% | 13% | -21% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3186 | -13% | -19% | 29% |
| 1 hour | Not trending | 4845 | -28% | -41% | 24% |
| 1 hour | Graduated | 6233 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1798 | -59% | -100% | 10% |
| 6 hours | Trending | 3112 | -32% | -47% | 20% |
| 6 hours | Not trending | 4701 | -40% | -64% | 18% |
| 6 hours | Graduated | 6086 | -29% | -42% | 22% |
| 6 hours | Still bonding | 1727 | -63% | -100% | 8% |
| 24 hours | Trending | 2920 | -37% | -68% | 14% |
| 24 hours | Not trending | 4455 | -46% | -78% | 13% |
| 24 hours | Graduated | 5751 | -35% | -64% | 15% |
| 24 hours | Still bonding | 1624 | -69% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2855 | -11% | -17% | 31% |
| 1 hour | Not copycat | 5180 | -29% | -39% | 23% |
| 6 hours | Copycat | 2775 | -28% | -41% | 22% |
| 6 hours | Not copycat | 5042 | -42% | -66% | 17% |
| 24 hours | Copycat | 2657 | -30% | -69% | 12% |
| 24 hours | Not copycat | 4722 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3324 | -18% | -32% | +499% | -68% | -44% | -84% |
| skip: only … top traders still holding | 2746 | -40% | -62% | -51% | -79% | -53% | -86% |
| skip: top traders already selling | 2482 | -24% | -41% | -42% | -68% | -54% | -82% |
| skip: coin is … min old | 1529 | -4% | -9% | -17% | -26% | -25% | -52% |
| skip: market cap $… outside range | 794 | -4% | -1% | -10% | -6% | -11% | -17% |
| skip: liquidity only $… | 462 | -31% | -100% | -50% | -100% | -50% | -100% |
| skip: no DEX Screener price yet | 338 | - | - | - | - | - | - |
| skip: top traders only bought $… | 310 | -22% | -5% | -23% | -9% | -30% | -34% |
| skip: already holding it | 60 | +19% | -35% | -47% | -74% | +3% | -88% |
| skip: already up …% since the alert | 19 | -17% | -51% | -77% | -87% | -89% | -93% |
| skip: bought it recently | 19 | -16% | -41% | -56% | -68% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
