# Paper-trading scoreboard

Updated 2026-12-22 19:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $12.38 (-87.6%) = cash $3.28 + open coins $9.10 (started $100.00)
- Closed trades: 321 | wins 83 | open 4
- Profit: -$88.72 | average win +$3.83 | average loss -$1.71
- Profit without the single best trade: -$101.36
- How trades ended: stop loss 236, take profit 81, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PS2 | 12-22 15:05 | $2.00 | +4% |
| MUNARA | 12-22 18:25 | $2.00 | -21% |
| Slopcoin | 12-22 18:55 | $2.00 | -5% |
| botbook | 12-22 19:25 | $2.00 | +81% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-22 07:50 | auracat | +$2.05 | take profit (+106%) |
| 12-22 09:10 | うみ | -$0.88 | stop loss (-43%) |
| 12-22 13:10 | ROOT | -$0.94 | stop loss (-46%) |
| 12-22 14:15 | CREW | -$0.86 | stop loss (-42%) |
| 12-22 15:05 | PI | -$1.64 | stop loss (-82%) |
| 12-22 16:05 | RATS | -$1.21 | stop loss (-60%) |
| 12-22 16:15 | GNCE | -$0.97 | stop loss (-48%) |
| 12-22 16:40 | SHIELD | -$1.19 | stop loss (-59%) |
| 12-22 17:15 | USERZERO | +$2.32 | take profit (+120%) |
| 12-22 17:40 | Melvin | +$2.16 | take profit (+112%) |

**Alert scorecard** (16451 FOMO alerts logged, 325 bought; 6567 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 14887 | -20% | -28% | 26% | +4% | -21% |
| 6 hours | 14626 | -0% | -53% | 19% | -15% | +0% |
| 24 hours | 13857 | +223% | -73% | 14% | -17% | +228% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 24 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5799 | -10% | -18% | 29% |
| 1 hour | Not trending | 9065 | -27% | -39% | 24% |
| 1 hour | Graduated | 11605 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3278 | -58% | -100% | 10% |
| 6 hours | Trending | 5675 | -26% | -41% | 21% |
| 6 hours | Not trending | 8928 | +16% | -62% | 18% |
| 6 hours | Graduated | 11388 | +19% | -38% | 23% |
| 6 hours | Still bonding | 3234 | -66% | -100% | 8% |
| 24 hours | Trending | 5366 | -27% | -65% | 16% |
| 24 hours | Not trending | 8476 | +382% | -78% | 13% |
| 24 hours | Graduated | 10751 | +17% | -61% | 17% |
| 24 hours | Still bonding | 3102 | +937% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4789 | -11% | -17% | 30% |
| 1 hour | Not copycat | 10098 | -25% | -34% | 24% |
| 6 hours | Copycat | 4713 | -24% | -41% | 22% |
| 6 hours | Not copycat | 9913 | +11% | -60% | 18% |
| 24 hours | Copycat | 4551 | -34% | -68% | 12% |
| 24 hours | Not copycat | 9306 | +349% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6567 | -16% | -27% | +244% | -58% | -37% | -76% |
| skip: only … top traders still holding | 4826 | -40% | -62% | -52% | -79% | -54% | -86% |
| skip: top traders already selling | 4612 | -16% | -39% | -35% | -67% | +760% | -82% |
| skip: coin is … min old | 3041 | -3% | -8% | -12% | -22% | -24% | -48% |
| skip: market cap $… outside range | 1402 | -5% | -2% | +340% | -8% | +355% | -24% |
| skip: liquidity only $… | 880 | -42% | -100% | -57% | -100% | -29% | -100% |
| skip: no DEX Screener price yet | 611 | - | - | - | - | - | - |
| skip: top traders only bought $… | 546 | -19% | -6% | -21% | -13% | -31% | -40% |
| skip: already holding it | 133 | +0% | -31% | -23% | -59% | +0% | -85% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -76% |
| skip: already up …% since the alert | 29 | -14% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
