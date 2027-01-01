# Paper-trading scoreboard

Updated 2027-01-01 16:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $1.67 (-98.3%) = cash $1.67 + open coins $0.00 (started $100.00)
- Closed trades: 337 | wins 85 | open 0
- Profit: -$98.33 | average win +$3.81 | average loss -$1.67
- Profit without the single best trade: -$110.97
- How trades ended: stop loss 250, take profit 83, time limit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 22:45 | Anikura | -$0.90 | stop loss (-44%) |
| 12-22 23:30 | LUG | -$0.98 | stop loss (-48%) |
| 12-23 18:50 | Harvo | +$2.87 | take profit (+149%) |
| 12-23 19:15 | boids | +$3.00 | take profit (+155%) |
| 12-23 22:45 | KoBpfB6P | -$1.34 | stop loss (-66%) |
| 12-23 23:35 | 6EPwAh9r | -$0.84 | stop loss (-41%) |
| 12-23 23:35 | G95tVtDY | -$1.19 | stop loss (-59%) |
| 12-23 23:40 | bobbles | -$0.94 | stop loss (-46%) |
| 12-24 01:15 | ELLIGATOR | -$1.47 | stop loss (-73%) |
| 12-24 02:25 | PELICAN | -$1.35 | stop loss (-67%) |

**Alert scorecard** (25123 FOMO alerts logged, 337 bought; 10042 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 22869 | -23% | -31% | 25% | +2% | -24% |
| 6 hours | 22642 | -15% | -57% | 18% | -18% | -15% |
| 24 hours | 22115 | +127% | -74% | 15% | -20% | +130% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 28 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 8876 | -12% | -19% | 29% |
| 1 hour | Not trending | 13967 | -30% | -44% | 23% |
| 1 hour | Graduated | 17753 | -12% | -18% | 30% |
| 1 hour | Still bonding | 5112 | -63% | -100% | 10% |
| 6 hours | Trending | 8800 | -29% | -44% | 21% |
| 6 hours | Not trending | 13816 | -7% | -67% | 16% |
| 6 hours | Graduated | 17580 | +0% | -42% | 21% |
| 6 hours | Still bonding | 5058 | -70% | -100% | 7% |
| 24 hours | Trending | 8640 | -25% | -66% | 17% |
| 24 hours | Not trending | 13449 | +226% | -79% | 13% |
| 24 hours | Graduated | 17183 | +4% | -63% | 17% |
| 24 hours | Still bonding | 4928 | +560% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 6889 | -13% | -20% | 29% |
| 1 hour | Not copycat | 15980 | -28% | -38% | 23% |
| 6 hours | Copycat | 6871 | -28% | -47% | 20% |
| 6 hours | Not copycat | 15771 | -10% | -64% | 17% |
| 24 hours | Copycat | 6740 | -36% | -70% | 13% |
| 24 hours | Not copycat | 15375 | +199% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 10042 | -18% | -28% | +145% | -59% | -36% | -77% |
| skip: only … top traders still holding | 7953 | -38% | -58% | -49% | -77% | -52% | -85% |
| skip: top traders already selling | 7057 | -20% | -43% | -42% | -71% | +444% | -83% |
| skip: coin is … min old | 4241 | -4% | -9% | -14% | -24% | -22% | -48% |
| skip: market cap $… outside range | 1942 | -7% | -3% | +241% | -10% | +243% | -25% |
| skip: liquidity only $… | 1465 | -54% | -100% | -60% | -100% | +11% | -100% |
| skip: top traders only bought $… | 846 | -24% | -9% | -25% | -20% | -31% | -46% |
| skip: no DEX Screener price yet | 798 | - | - | - | - | - | - |
| skip: bet $… is under the $… minimum buy | 219 | -17% | -54% | -41% | -82% | -35% | -92% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: already up …% since the alert | 49 | -14% | -47% | -45% | -73% | -74% | -91% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: coin launch time unknown | 27 | +1% | +4% | +23% | +27% | +127% | +21% |
| skip: big-name copycat (…) | 21 | -2% | -17% | -73% | -92% | -90% | -95% |

## Coinbase trend rules

- Not started yet.
