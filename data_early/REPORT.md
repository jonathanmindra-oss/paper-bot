# Paper-trading scoreboard

Updated 2026-12-10 22:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $38.74 (-61.3%) = cash $27.68 + open coins $11.06 (started $100.00)
- Closed trades: 133 | wins 32 | open 4
- Profit: -$62.78 | average win +$5.39 | average loss -$2.33
- Profit without the single best trade: -$75.42
- How trades ended: stop loss 100, take profit 32, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | -1% |
| T37 | 12-10 22:05 | $2.29 | -2% |
| PIXIE | 12-10 22:10 | $2.29 | +72% |
| 5TPuT3xi | 12-10 22:45 | $2.23 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 04:40 | SCAT | -$1.17 | stop loss (-45%) |
| 12-10 07:30 | QINU | -$1.50 | stop loss (-58%) |
| 12-10 09:15 | DEBTDOG | -$2.33 | stop loss (-87%) |
| 12-10 15:40 | LHASO | -$1.33 | stop loss (-52%) |
| 12-10 16:15 | PUMPFILES | -$2.07 | stop loss (-84%) |
| 12-10 16:35 | bob | +$3.14 | take profit (+140%) |
| 12-10 17:50 | Satoimo | -$1.16 | stop loss (-45%) |
| 12-10 18:10 | ALPHABET | -$1.44 | stop loss (-58%) |
| 12-10 18:50 | ABTC | -$1.15 | stop loss (-48%) |
| 12-10 22:35 | billy | -$1.00 | stop loss (-42%) |

**Alert scorecard** (6211 FOMO alerts logged, 137 bought; 2362 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5654 | -21% | -30% | 25% | +24% | -22% |
| 6 hours | 5474 | -36% | -56% | 19% | -32% | -36% |
| 24 hours | 4875 | -37% | -75% | 14% | -15% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2221 | -13% | -21% | 28% |
| 1 hour | Not trending | 3429 | -26% | -41% | 24% |
| 1 hour | Graduated | 4375 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1275 | -56% | -100% | 10% |
| 6 hours | Trending | 2140 | -29% | -45% | 20% |
| 6 hours | Not trending | 3330 | -40% | -64% | 18% |
| 6 hours | Graduated | 4221 | -27% | -41% | 22% |
| 6 hours | Still bonding | 1249 | -63% | -100% | 8% |
| 24 hours | Trending | 1902 | -28% | -67% | 16% |
| 24 hours | Not trending | 2969 | -42% | -79% | 14% |
| 24 hours | Graduated | 3778 | -28% | -63% | 17% |
| 24 hours | Still bonding | 1093 | -66% | -100% | 6% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2067 | -11% | -18% | 31% |
| 1 hour | Not copycat | 3587 | -27% | -40% | 22% |
| 6 hours | Copycat | 2020 | -24% | -42% | 25% |
| 6 hours | Not copycat | 3454 | -42% | -65% | 16% |
| 24 hours | Copycat | 1838 | -21% | -69% | 14% |
| 24 hours | Not copycat | 3037 | -46% | -79% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2362 | -19% | -32% | +744% | -69% | -45% | -87% |
| skip: only … top traders still holding | 1920 | -41% | -66% | -53% | -80% | -46% | -88% |
| skip: top traders already selling | 1709 | -25% | -42% | -42% | -70% | -48% | -83% |
| skip: coin is … min old | 1093 | -5% | -9% | -14% | -26% | -18% | -51% |
| skip: market cap $… outside range | 531 | -5% | -2% | -7% | -4% | -14% | -11% |
| skip: liquidity only $… | 333 | -12% | -100% | -38% | -100% | -48% | -100% |
| skip: top traders only bought $… | 228 | -18% | -4% | -19% | -5% | -23% | -25% |
| skip: no DEX Screener price yet | 174 | - | - | - | - | - | - |
| skip: already holding it | 48 | +29% | -40% | -48% | -76% | +6% | -91% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -80% | -89% |
| skip: already up …% since the alert | 14 | -11% | -44% | -75% | -77% | -86% | -91% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
