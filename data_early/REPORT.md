# Paper-trading scoreboard

Updated 2026-12-13 05:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $32.35 (-67.7%) = cash $30.04 + open coins $2.31 (started $100.00)
- Closed trades: 163 | wins 42 | open 1
- Profit: -$67.96 | average win +$4.62 | average loss -$2.16
- Profit without the single best trade: -$80.60
- How trades ended: stop loss 120, take profit 41, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Floor | 12-13 02:40 | $2.00 | +16% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-12 16:10 | FAUCAT | +$2.63 | take profit (+136%) |
| 12-12 18:30 | Krillion | +$2.07 | take profit (+102%) |
| 12-12 19:20 | Eagle | -$1.72 | stop loss (-76%) |
| 12-12 19:25 | BLOXPAY | +$2.11 | take profit (+103%) |
| 12-12 20:25 | BINARY | -$1.26 | stop loss (-55%) |
| 12-12 19:45 | Reservoir | -$1.83 | stop loss (-80%) |
| 12-12 22:55 | GAS | -$1.36 | stop loss (-61%) |
| 12-12 22:35 | AUAI | -$0.98 | stop loss (-43%) |
| 12-12 23:30 | NWB | -$1.17 | stop loss (-56%) |
| 12-13 02:35 | Bankpocalypse | -$1.09 | stop loss (-53%) |

**Alert scorecard** (8254 FOMO alerts logged, 164 bought; 3098 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 7454 | -22% | -30% | 25% | +15% | -23% |
| 6 hours | 7317 | -37% | -56% | 19% | -29% | -37% |
| 24 hours | 6849 | -42% | -74% | 13% | -20% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2957 | -14% | -20% | 28% |
| 1 hour | Not trending | 4493 | -28% | -41% | 24% |
| 1 hour | Graduated | 5809 | -12% | -18% | 30% |
| 1 hour | Still bonding | 1641 | -58% | -100% | 10% |
| 6 hours | Trending | 2896 | -31% | -46% | 20% |
| 6 hours | Not trending | 4417 | -41% | -64% | 18% |
| 6 hours | Graduated | 5701 | -29% | -42% | 22% |
| 6 hours | Still bonding | 1612 | -67% | -100% | 8% |
| 24 hours | Trending | 2714 | -36% | -69% | 14% |
| 24 hours | Not trending | 4131 | -46% | -78% | 13% |
| 24 hours | Graduated | 5333 | -35% | -64% | 15% |
| 24 hours | Still bonding | 1512 | -68% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2685 | -12% | -17% | 31% |
| 1 hour | Not copycat | 4769 | -28% | -40% | 22% |
| 6 hours | Copycat | 2637 | -27% | -41% | 23% |
| 6 hours | Not copycat | 4680 | -43% | -66% | 17% |
| 24 hours | Copycat | 2525 | -31% | -69% | 12% |
| 24 hours | Not copycat | 4324 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3098 | -17% | -32% | +539% | -67% | -44% | -85% |
| skip: only … top traders still holding | 2560 | -40% | -63% | -54% | -79% | -52% | -87% |
| skip: top traders already selling | 2290 | -25% | -41% | -42% | -69% | -54% | -82% |
| skip: coin is … min old | 1401 | -4% | -9% | -16% | -25% | -24% | -52% |
| skip: market cap $… outside range | 743 | -4% | -1% | -10% | -6% | -19% | -17% |
| skip: liquidity only $… | 418 | -25% | -100% | -46% | -100% | -48% | -100% |
| skip: top traders only bought $… | 292 | -21% | -5% | -24% | -10% | -28% | -32% |
| skip: no DEX Screener price yet | 288 | - | - | - | - | - | - |
| skip: already holding it | 54 | +27% | -32% | -44% | -76% | +8% | -89% |
| skip: already up …% since the alert | 19 | -12% | -44% | -78% | -84% | -88% | -93% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
