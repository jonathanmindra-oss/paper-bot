# Paper-trading scoreboard

Updated 2026-12-21 01:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $16.68 (-83.3%) = cash $16.68 + open coins $0.00 (started $100.00)
- Closed trades: 284 | wins 74 | open 0
- Profit: -$83.32 | average win +$3.94 | average loss -$1.79
- Profit without the single best trade: -$95.96
- How trades ended: stop loss 208, take profit 72, time limit 4

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-20 13:10 | DOR | -$1.62 | stop loss (-81%) |
| 12-20 16:30 | NISEAI | +$10.83 | take profit (+555%) |
| 12-20 18:00 | R3D | -$0.88 | stop loss (-43%) |
| 12-20 18:50 | RUNES | +$2.21 | take profit (+115%) |
| 12-20 21:25 | BITCOIN | -$0.89 | stop loss (-43%) |
| 12-20 21:35 | Hoppy | +$2.27 | take profit (+118%) |
| 12-20 22:45 | InkLaunch | +$3.86 | take profit (+199%) |
| 12-21 00:10 | Pumpai | -$1.87 | stop loss (-93%) |
| 12-21 01:30 | OPENFACE | -$1.37 | stop loss (-68%) |
| 12-21 01:49 | PABLITO | -$1.91 | stop loss (-96%) |

**Alert scorecard** (14691 FOMO alerts logged, 284 bought; 5748 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 13278 | -21% | -28% | 26% | +6% | -22% |
| 6 hours | 13101 | -34% | -54% | 19% | -21% | -34% |
| 24 hours | 12561 | +212% | -72% | 15% | -12% | +217% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 15 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5152 | -11% | -18% | 29% |
| 1 hour | Not trending | 8111 | -28% | -39% | 23% |
| 1 hour | Graduated | 10323 | -10% | -16% | 30% |
| 1 hour | Still bonding | 2951 | -61% | -100% | 10% |
| 6 hours | Trending | 5079 | -26% | -41% | 21% |
| 6 hours | Not trending | 8013 | -39% | -63% | 18% |
| 6 hours | Graduated | 10171 | -25% | -38% | 23% |
| 6 hours | Still bonding | 2926 | -67% | -100% | 7% |
| 24 hours | Trending | 4863 | -26% | -64% | 17% |
| 24 hours | Not trending | 7689 | +363% | -78% | 13% |
| 24 hours | Graduated | 9752 | -27% | -61% | 17% |
| 24 hours | Still bonding | 2805 | +1044% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4433 | -11% | -17% | 30% |
| 1 hour | Not copycat | 8845 | -27% | -35% | 23% |
| 6 hours | Copycat | 4395 | -24% | -41% | 22% |
| 6 hours | Not copycat | 8706 | -39% | -62% | 18% |
| 24 hours | Copycat | 4298 | -32% | -66% | 13% |
| 24 hours | Not copycat | 8263 | +339% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5748 | -17% | -28% | +276% | -58% | -43% | -77% |
| skip: only … top traders still holding | 4372 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 4039 | -17% | -39% | -35% | -67% | +830% | -81% |
| skip: coin is … min old | 2643 | -4% | -9% | -15% | -23% | -24% | -48% |
| skip: market cap $… outside range | 1297 | -5% | -2% | -11% | -8% | -15% | -23% |
| skip: liquidity only $… | 807 | -42% | -100% | -55% | -100% | -24% | -100% |
| skip: no DEX Screener price yet | 572 | - | - | - | - | - | - |
| skip: top traders only bought $… | 493 | -18% | -6% | -23% | -13% | -29% | -38% |
| skip: already holding it | 110 | +6% | -29% | -19% | -57% | +7% | -86% |
| skip: bought it recently | 32 | -3% | -30% | -41% | -56% | -44% | -82% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -90% | -89% |

## Coinbase trend rules

- Not started yet.
