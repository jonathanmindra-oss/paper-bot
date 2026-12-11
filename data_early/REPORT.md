# Paper-trading scoreboard

Updated 2026-12-11 00:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $37.11 (-62.9%) = cash $28.11 + open coins $9.00 (started $100.00)
- Closed trades: 136 | wins 33 | open 4
- Profit: -$62.35 | average win +$5.31 | average loss -$2.31
- Profit without the single best trade: -$74.99
- How trades ended: stop loss 102, take profit 33, time limit 1

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| SpiderMan | 12-10 00:15 | $2.73 | -10% |
| T37 | 12-10 22:05 | $2.29 | -8% |
| BDY | 12-11 00:30 | $2.26 | -1% |
| VOICES | 12-11 00:30 | $2.26 | -1% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-10 15:40 | LHASO | -$1.33 | stop loss (-52%) |
| 12-10 16:15 | PUMPFILES | -$2.07 | stop loss (-84%) |
| 12-10 16:35 | bob | +$3.14 | take profit (+140%) |
| 12-10 17:50 | Satoimo | -$1.16 | stop loss (-45%) |
| 12-10 18:10 | ALPHABET | -$1.44 | stop loss (-58%) |
| 12-10 18:50 | ABTC | -$1.15 | stop loss (-48%) |
| 12-10 23:05 | PIXIE | +$2.72 | take profit (+123%) |
| 12-10 22:35 | billy | -$1.00 | stop loss (-42%) |
| 12-10 22:55 | 5TPuT3xi | -$0.98 | stop loss (-43%) |
| 12-10 23:45 | 3RD | -$1.31 | stop loss (-55%) |

**Alert scorecard** (6299 FOMO alerts logged, 140 bought; 2384 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 5763 | -21% | -31% | 25% | +22% | -22% |
| 6 hours | 5556 | -36% | -56% | 19% | -32% | -36% |
| 24 hours | 4934 | -36% | -75% | 15% | -14% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 2268 | -14% | -21% | 28% |
| 1 hour | Not trending | 3491 | -26% | -41% | 24% |
| 1 hour | Graduated | 4459 | -11% | -18% | 30% |
| 1 hour | Still bonding | 1300 | -56% | -100% | 10% |
| 6 hours | Trending | 2174 | -29% | -45% | 20% |
| 6 hours | Not trending | 3378 | -40% | -64% | 18% |
| 6 hours | Graduated | 4288 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1264 | -64% | -100% | 8% |
| 24 hours | Trending | 1932 | -27% | -67% | 16% |
| 24 hours | Not trending | 2998 | -42% | -79% | 14% |
| 24 hours | Graduated | 3815 | -28% | -63% | 17% |
| 24 hours | Still bonding | 1115 | -64% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2087 | -11% | -18% | 31% |
| 1 hour | Not copycat | 3676 | -28% | -41% | 22% |
| 6 hours | Copycat | 2044 | -25% | -42% | 25% |
| 6 hours | Not copycat | 3512 | -42% | -65% | 16% |
| 24 hours | Copycat | 1844 | -21% | -69% | 14% |
| 24 hours | Not copycat | 3090 | -45% | -79% | 15% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 2384 | -20% | -32% | +732% | -68% | -44% | -87% |
| skip: only … top traders still holding | 1939 | -41% | -66% | -53% | -80% | -46% | -88% |
| skip: top traders already selling | 1746 | -25% | -42% | -42% | -69% | -48% | -83% |
| skip: coin is … min old | 1105 | -5% | -9% | -14% | -26% | -18% | -51% |
| skip: market cap $… outside range | 534 | -5% | -2% | -7% | -4% | -14% | -11% |
| skip: liquidity only $… | 340 | -14% | -100% | -39% | -100% | -40% | -100% |
| skip: top traders only bought $… | 232 | -18% | -4% | -20% | -5% | -23% | -25% |
| skip: no DEX Screener price yet | 176 | - | - | - | - | - | - |
| skip: already holding it | 48 | +27% | -39% | -48% | -76% | +8% | -90% |
| skip: bought it recently | 17 | -11% | -34% | -53% | -63% | -70% | -85% |
| skip: already up …% since the alert | 15 | -15% | -51% | -75% | -77% | -86% | -91% |
| skip: big-name copycat (…) | 7 | -32% | -67% | -90% | -91% | -94% | -95% |

## Coinbase trend rules

- Not started yet.
