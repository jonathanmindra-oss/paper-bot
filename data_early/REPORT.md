# Paper-trading scoreboard

Updated 2026-12-29 23:35 UTC. Fake money only.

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

**Alert scorecard** (22780 FOMO alerts logged, 337 bought; 8918 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 20608 | -23% | -31% | 25% | +2% | -24% |
| 6 hours | 20386 | -13% | -57% | 18% | -18% | -13% |
| 24 hours | 20062 | +145% | -74% | 15% | -20% | +148% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 28 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 8087 | -12% | -19% | 29% |
| 1 hour | Not trending | 12495 | -31% | -43% | 22% |
| 1 hour | Graduated | 16071 | -12% | -18% | 29% |
| 1 hour | Still bonding | 4533 | -63% | -100% | 10% |
| 6 hours | Trending | 7987 | -28% | -44% | 20% |
| 6 hours | Not trending | 12373 | -3% | -66% | 16% |
| 6 hours | Graduated | 15889 | +3% | -42% | 21% |
| 6 hours | Still bonding | 4493 | -71% | -100% | 6% |
| 24 hours | Trending | 7890 | -25% | -65% | 17% |
| 24 hours | Not trending | 12146 | +256% | -79% | 13% |
| 24 hours | Graduated | 15660 | +7% | -62% | 17% |
| 24 hours | Still bonding | 4398 | +637% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 6342 | -13% | -20% | 29% |
| 1 hour | Not copycat | 14266 | -28% | -37% | 23% |
| 6 hours | Copycat | 6262 | -27% | -46% | 20% |
| 6 hours | Not copycat | 14124 | -7% | -63% | 17% |
| 24 hours | Copycat | 6134 | -37% | -70% | 12% |
| 24 hours | Not copycat | 13928 | +225% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 8918 | -18% | -28% | +168% | -57% | -37% | -76% |
| skip: only … top traders still holding | 6896 | -39% | -60% | -52% | -77% | -52% | -85% |
| skip: top traders already selling | 6539 | -20% | -42% | -41% | -70% | +482% | -82% |
| skip: coin is … min old | 3966 | -5% | -9% | -14% | -24% | -24% | -47% |
| skip: market cap $… outside range | 1732 | -7% | -3% | +272% | -10% | +273% | -25% |
| skip: liquidity only $… | 1329 | -55% | -100% | -63% | -100% | +16% | -100% |
| skip: no DEX Screener price yet | 786 | - | - | - | - | - | - |
| skip: top traders only bought $… | 778 | -24% | -8% | -24% | -19% | -32% | -46% |
| skip: bet $… is under the $… minimum buy | 165 | -15% | -55% | -39% | -82% | -29% | -91% |
| skip: already holding it | 135 | -1% | -32% | -28% | -65% | -10% | -87% |
| skip: already up …% since the alert | 43 | -9% | -42% | -44% | -71% | -74% | -91% |
| skip: bought it recently | 33 | -3% | -27% | -39% | -49% | -46% | -74% |
| skip: coin launch time unknown | 25 | +1% | +4% | +25% | +46% | +132% | +21% |
| skip: big-name copycat (…) | 16 | -5% | -65% | -84% | -92% | -88% | -95% |

## Coinbase trend rules

- Not started yet.
