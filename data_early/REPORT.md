# Paper-trading scoreboard

Updated 2026-12-04 12:55 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $115.10 (+15.1%) = cash $105.99 + open coins $9.11 (started $100.00)
- Closed trades: 26 | wins 9 | open 1
- Profit: +$12.97 | average win +$8.29 | average loss -$3.63
- Profit without the single best trade: +$0.33
- How trades ended: stop loss 17, take profit 9

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| Suzy | 12-04 12:40 | $6.98 | +31% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-04 02:20 | MINECRAFT2 | +$5.74 | take profit (+107%) |
| 12-04 03:35 | MOOSUZY | +$6.04 | take profit (+106%) |
| 12-04 03:55 | Totem | -$2.69 | stop loss (-42%) |
| 12-04 04:50 | BOB | -$2.58 | stop loss (-41%) |
| 12-04 04:45 | VAEL | -$3.10 | stop loss (-50%) |
| 12-04 05:45 | BUFFETT | +$6.91 | take profit (+124%) |
| 12-04 06:15 | Jesus | +$6.62 | take profit (+111%) |
| 12-04 12:35 | Speter | +$9.57 | take profit (+150%) |
| 12-04 12:55 | Lucy | -$3.35 | stop loss (-50%) |
| 12-04 12:40 | Doomo | -$3.07 | stop loss (-46%) |

**Alert scorecard** (1205 FOMO alerts logged, 27 bought; 342 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 1099 | -20% | -26% | 27% | +16% | -20% |
| 6 hours | 1009 | -39% | -54% | 22% | -29% | -39% |
| 24 hours | 246 | -38% | -54% | 17% | -92% | -37% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no trending tag, 0 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 462 | -15% | -21% | 26% |
| 1 hour | Not trending | 637 | -23% | -32% | 28% |
| 1 hour | Graduated | 910 | -10% | -19% | 29% |
| 1 hour | Still bonding | 189 | -66% | -100% | 15% |
| 6 hours | Trending | 426 | -35% | -49% | 22% |
| 6 hours | Not trending | 583 | -42% | -58% | 23% |
| 6 hours | Graduated | 834 | -31% | -43% | 26% |
| 6 hours | Still bonding | 175 | -78% | -100% | 6% |
| 24 hours | Trending | 122 | -35% | -57% | 15% |
| 24 hours | Not trending | 124 | -41% | -45% | 19% |
| 24 hours | Graduated | 218 | -31% | -40% | 18% |
| 24 hours | Still bonding | 28 | -90% | -100% | 4% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 490 | -9% | -18% | 29% |
| 1 hour | Not copycat | 609 | -28% | -36% | 26% |
| 6 hours | Copycat | 429 | -36% | -49% | 21% |
| 6 hours | Not copycat | 580 | -41% | -60% | 23% |
| 24 hours | Copycat | 92 | -56% | -71% | 8% |
| 24 hours | Not copycat | 154 | -27% | -40% | 22% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: only … top traders still holding | 354 | -33% | -66% | -57% | -79% | -35% | -59% |
| skip: under … FOMO traders | 342 | -23% | -39% | +5512% | -64% | -59% | -84% |
| skip: top traders already selling | 328 | -26% | -40% | -48% | -67% | -67% | -82% |
| skip: coin is … min old | 208 | -7% | -14% | -23% | -31% | -23% | -60% |
| skip: market cap $… outside range | 156 | -5% | -2% | -0% | +2% | -9% | -6% |
| skip: liquidity only $… | 50 | -60% | -100% | -81% | -100% | -85% | -96% |
| skip: top traders only bought $… | 36 | -8% | -2% | -4% | +4% | -18% | +1% |
| skip: no DEX Screener price yet | 24 | - | - | - | - | - | - |
| skip: already holding it | 12 | +143% | +184% | -8% | -92% | - | - |
| skip: big-name copycat (…) | 5 | -65% | -67% | - | - | - | - |
| skip: bought it recently | 3 | -19% | -21% | -61% | -49% | - | - |
| skip: already up …% since the alert | 2 | +192% | +192% | -79% | -79% | - | - |

## Coinbase trend rules

- Not started yet.
