# Paper-trading scoreboard

Updated 2026-12-11 03:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $35.75 (-64.3%) = cash $28.22 + open coins $7.53 (started $100.00)
- Closed trades: 138 | wins 33 | open 3
- Profit: -$64.64 | average win +$5.31 | average loss -$2.29
- Profit without the single best trade: -$77.28
- How trades ended: stop loss 104, take profit 33, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | -22% |
| T37 | 12-10 22:05 | $2.29 | -4% |
| Sasha | 12-11 03:20 | $2.12 | +53% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 16:35 | bob | +$3.14 | take profit (+140%) |
| 12-10 17:50 | Satoimo | -$1.16 | stop loss (-45%) |
| 12-10 18:10 | ALPHABET | -$1.44 | stop loss (-58%) |
| 12-10 18:50 | ABTC | -$1.15 | stop loss (-48%) |
| 12-10 23:05 | PIXIE | +$2.72 | take profit (+123%) |
| 12-10 22:35 | billy | -$1.00 | stop loss (-42%) |
| 12-10 22:55 | 5TPuT3xi | -$0.98 | stop loss (-43%) |
| 12-10 23:45 | 3RD | -$1.31 | stop loss (-55%) |
| 12-11 00:35 | BDY | -$1.04 | stop loss (-45%) |
| 12-11 00:50 | VOICES | -$1.25 | stop loss (-54%) |

**Alert scorecard** (6446 FOMO alerts logged, 141 bought; 2433 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5890 | -21% | -30% | 25% | +20% | -22% |
| 6 hours | 5642 | -36% | -56% | 19% | -32% | -36% |
| 24 hours | 5095 | -36% | -74% | 15% | -18% | -36% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2317 | -13% | -21% | 28% |
| 1 hour | Not trending | 3569 | -27% | -41% | 24% |
| 1 hour | Graduated | 4560 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1326 | -57% | -100% | 10% |
| 6 hours | Trending | 2216 | -30% | -45% | 19% |
| 6 hours | Not trending | 3422 | -40% | -64% | 18% |
| 6 hours | Graduated | 4364 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1274 | -64% | -100% | 8% |
| 24 hours | Trending | 2001 | -28% | -67% | 16% |
| 24 hours | Not trending | 3090 | -41% | -79% | 14% |
| 24 hours | Graduated | 3951 | -28% | -62% | 17% |
| 24 hours | Still bonding | 1140 | -62% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2140 | -11% | -18% | 31% |
| 1 hour | Not copycat | 3750 | -28% | -41% | 22% |
| 6 hours | Copycat | 2064 | -25% | -43% | 24% |
| 6 hours | Not copycat | 3578 | -42% | -65% | 16% |
| 24 hours | Copycat | 1906 | -21% | -69% | 15% |
| 24 hours | Not copycat | 3189 | -45% | -78% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2433 | -20% | -32% | +707% | -68% | -43% | -86% |
| skip: only … top traders still holding | 1976 | -41% | -66% | -53% | -80% | -46% | -87% |
| skip: top traders already selling | 1799 | -24% | -41% | -42% | -70% | -48% | -82% |
| skip: coin is … min old | 1140 | -5% | -9% | -15% | -26% | -16% | -50% |
| skip: market cap $… outside range | 541 | -5% | -2% | -7% | -4% | -14% | -11% |
| skip: liquidity only $… | 347 | -16% | -100% | -40% | -100% | -36% | -100% |
| skip: top traders only bought $… | 236 | -19% | -5% | -19% | -5% | -25% | -28% |
| skip: no DEX Screener price yet | 178 | - | - | - | - | - | - |
| skip: already holding it | 49 | +27% | -39% | -48% | -76% | +4% | -90% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -71% | -85% |
| skip: already up …% since the alert | 15 | -15% | -51% | -76% | -79% | -86% | -91% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -89% | -90% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
