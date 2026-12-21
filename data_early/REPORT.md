# Paper-trading scoreboard

Updated 2026-12-21 23:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $10.28 (-89.7%) = cash $5.80 + open coins $4.48 (started $100.00)
- Closed trades: 299 | wins 77 | open 2
- Profit: -$90.20 | average win +$3.88 | average loss -$1.75
- Profit without the single best trade: -$102.84
- How trades ended: stop loss 220, take profit 75, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| GLAB | 12-21 22:45 | $2.00 | -36% |
| LANA | 12-21 23:40 | $2.00 | +61% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-21 07:40 | Timothée | +$2.04 | take profit (+106%) |
| 12-21 13:25 | ROBODATA | -$0.84 | stop loss (-41%) |
| 12-21 14:40 | AREYOUGAY | -$1.14 | stop loss (-56%) |
| 12-21 16:05 | PSC | -$1.04 | stop loss (-51%) |
| 12-21 20:40 | perc | +$2.98 | take profit (+154%) |
| 12-21 18:45 | Inked | -$1.03 | stop loss (-50%) |
| 12-21 18:40 | GRAB | -$1.32 | stop loss (-66%) |
| 12-21 21:10 | Vodka | +$2.05 | take profit (+107%) |
| 12-21 20:50 | LOOM | -$1.12 | stop loss (-55%) |
| 12-21 22:45 | Petryk | -$1.03 | stop loss (-51%) |

**Alert scorecard** (15554 FOMO alerts logged, 301 bought; 6103 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 14018 | -21% | -28% | 26% | +3% | -22% |
| 6 hours | 13776 | +1% | -53% | 19% | -22% | +2% |
| 24 hours | 13252 | +199% | -72% | 15% | -13% | +203% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 15 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5425 | -12% | -18% | 29% |
| 1 hour | Not trending | 8578 | -28% | -39% | 23% |
| 1 hour | Graduated | 10892 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3122 | -61% | -100% | 10% |
| 6 hours | Trending | 5342 | -26% | -41% | 21% |
| 6 hours | Not trending | 8419 | +19% | -63% | 18% |
| 6 hours | Graduated | 10689 | +21% | -38% | 22% |
| 6 hours | Still bonding | 3083 | -67% | -100% | 7% |
| 24 hours | Trending | 5144 | -28% | -64% | 17% |
| 24 hours | Not trending | 8093 | +343% | -78% | 13% |
| 24 hours | Graduated | 10306 | -28% | -61% | 17% |
| 24 hours | Still bonding | 2942 | +993% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4592 | -11% | -17% | 30% |
| 1 hour | Not copycat | 9426 | -27% | -35% | 23% |
| 6 hours | Copycat | 4535 | -25% | -41% | 22% |
| 6 hours | Not copycat | 9241 | +14% | -61% | 18% |
| 24 hours | Copycat | 4431 | -33% | -67% | 12% |
| 24 hours | Not copycat | 8821 | +315% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6103 | -17% | -28% | +262% | -58% | -39% | -77% |
| skip: only … top traders still holding | 4626 | -41% | -61% | -52% | -78% | -53% | -86% |
| skip: top traders already selling | 4295 | -18% | -40% | -36% | -67% | +793% | -81% |
| skip: coin is … min old | 2837 | -4% | -8% | -13% | -23% | -25% | -49% |
| skip: market cap $… outside range | 1339 | -6% | -2% | +359% | -8% | -16% | -24% |
| skip: liquidity only $… | 847 | -40% | -100% | -55% | -100% | -26% | -100% |
| skip: no DEX Screener price yet | 600 | - | - | - | - | - | - |
| skip: top traders only bought $… | 518 | -19% | -6% | -23% | -13% | -29% | -37% |
| skip: already holding it | 117 | +5% | -28% | -20% | -56% | +5% | -84% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
