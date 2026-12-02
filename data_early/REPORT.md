# Paper-trading scoreboard

Updated 2026-12-02 09:20 UTC. Fake money only.

**Problem: the memes bot failed on its last run (2026-12-02 09:20 UTC): HTTPError: HTTP Error 429: Too Many Requests. Last good run: 2026-12-02 09:15.**

## Meme coins (copying FOMO top traders)

- Account value: $32.51 (-35.0%) = cash $32.51 + open coins $0.00 (started $50.00)
- Closed trades: 22 | wins 4 | open 0
- Profit: -$17.49 | average win +$4.58 | average loss -$1.99
- Profit without the single best trade: -$23.23
- How trades ended: stop loss 18, take profit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 11-30 21:25 | Winston | -$1.06 | stop loss (-45%) |
| 11-30 21:25 | geeg | +$5.74 | take profit (+261%) |
| 11-30 21:20 | PQCWALLET | -$1.25 | stop loss (-55%) |
| 12-01 00:10 | 🟢 | -$1.14 | stop loss (-45%) |
| 11-30 23:25 | XORA | -$2.00 | stop loss (-81%) |
| 11-30 23:05 | MOG | -$1.17 | stop loss (-46%) |
| 11-30 23:35 | Uribo | -$1.15 | stop loss (-49%) |
| 12-01 02:40 | pork | -$0.95 | stop loss (-43%) |
| 12-01 03:40 | LMSM | -$0.97 | stop loss (-44%) |
| 12-01 02:25 | Hanami | -$1.26 | stop loss (-58%) |

**Alert scorecard** (2135 FOMO alerts logged, 22 bought; 339 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1885 | -30% | -37% | 22% | -24% | -30% |
| 6 hours | 1785 | -43% | -71% | 16% | -70% | -43% |
| 24 hours | 1197 | -56% | -87% | 10% | -69% | -56% |

Fees + slippage on a $3 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 6 alerts with no trending tag, 3 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 868 | -22% | -27% | 24% |
| 1 hour | Not trending | 1013 | -36% | -50% | 19% |
| 1 hour | Graduated | 1513 | -19% | -24% | 25% |
| 1 hour | Still bonding | 370 | -72% | -100% | 8% |
| 6 hours | Trending | 819 | -35% | -65% | 19% |
| 6 hours | Not trending | 962 | -50% | -76% | 15% |
| 6 hours | Graduated | 1443 | -36% | -59% | 19% |
| 6 hours | Still bonding | 341 | -74% | -100% | 5% |
| 24 hours | Trending | 530 | -52% | -86% | 11% |
| 24 hours | Not trending | 663 | -60% | -87% | 9% |
| 24 hours | Graduated | 967 | -53% | -81% | 11% |
| 24 hours | Still bonding | 229 | -71% | -100% | 5% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 521 | -19% | -32% | 21% |
| 1 hour | Not copycat | 1364 | -34% | -41% | 22% |
| 6 hours | Copycat | 505 | -28% | -72% | 19% |
| 6 hours | Not copycat | 1280 | -49% | -71% | 15% |
| 24 hours | Copycat | 313 | -52% | -86% | 11% |
| 24 hours | Not copycat | 884 | -58% | -87% | 10% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 708 | -29% | -39% | -41% | -77% | -56% | -85% |
| skip: top traders already selling | 552 | -40% | -52% | -50% | -77% | -68% | -88% |
| skip: only … top traders still holding | 488 | -32% | -69% | -44% | -84% | -50% | -92% |
| skip: coin is … min old | 189 | -10% | -8% | -28% | -25% | -46% | -58% |
| skip: market cap $… outside range | 169 | -5% | -1% | -13% | -2% | -26% | -24% |
| skip: liquidity only $… | 126 | -66% | -100% | -72% | -100% | -63% | -100% |
| skip: no DEX Screener price yet | 79 | - | - | - | - | - | - |
| skip: top traders only bought $… | 58 | -28% | -10% | -35% | -38% | -58% | -86% |
| skip: bet $… is under the $… minimum buy | 47 | -23% | -49% | -4% | -73% | -76% | -77% |
| skip: already holding it | 15 | -16% | -38% | -59% | -73% | -71% | -88% |
| skip: too big too young | 8 | -51% | -100% | -100% | -100% | -100% | -100% |
| skip: big-name copycat (…) | 6 | -17% | -22% | -69% | -78% | -72% | -72% |
| skip: bought it recently | 5 | -43% | -43% | -55% | -43% | -53% | -56% |
| skip: already up …% since the alert | 2 | -56% | -56% | -85% | -85% | -95% | -95% |

## Coinbase trend rules

- Not started yet.
