# Paper-trading scoreboard

Updated 2026-12-21 19:20 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $9.54 (-90.5%) = cash $2.92 + open coins $6.62 (started $100.00)
- Closed trades: 295 | wins 75 | open 2
- Profit: -$93.08 | average win +$3.91 | average loss -$1.76
- Profit without the single best trade: -$105.72
- How trades ended: stop loss 218, take profit 73, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| perc | 12-21 17:50 | $2.00 | +56% |
| Vodka | 12-21 18:50 | $2.00 | +76% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-21 04:29 | bork | -$0.97 | stop loss (-47%) |
| 12-21 06:05 | BETKOIN | -$1.16 | stop loss (-57%) |
| 12-21 07:05 | SIGIL | -$0.88 | stop loss (-43%) |
| 12-21 07:25 | VIBE | -$1.77 | stop loss (-88%) |
| 12-21 07:40 | Timothée | +$2.04 | take profit (+106%) |
| 12-21 13:25 | ROBODATA | -$0.84 | stop loss (-41%) |
| 12-21 14:40 | AREYOUGAY | -$1.14 | stop loss (-56%) |
| 12-21 16:05 | PSC | -$1.04 | stop loss (-51%) |
| 12-21 18:45 | Inked | -$1.03 | stop loss (-50%) |
| 12-21 18:40 | GRAB | -$1.32 | stop loss (-66%) |

**Alert scorecard** (15308 FOMO alerts logged, 297 bought; 5987 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 13808 | -21% | -28% | 26% | +3% | -22% |
| 6 hours | 13659 | -34% | -53% | 19% | -23% | -34% |
| 24 hours | 13087 | +202% | -72% | 15% | -13% | +206% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 15 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5352 | -11% | -18% | 29% |
| 1 hour | Not trending | 8441 | -28% | -39% | 23% |
| 1 hour | Graduated | 10715 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3089 | -60% | -100% | 10% |
| 6 hours | Trending | 5289 | -26% | -41% | 21% |
| 6 hours | Not trending | 8355 | -39% | -63% | 18% |
| 6 hours | Graduated | 10597 | -25% | -38% | 22% |
| 6 hours | Still bonding | 3058 | -67% | -100% | 7% |
| 24 hours | Trending | 5071 | -27% | -64% | 17% |
| 24 hours | Not trending | 8007 | +347% | -77% | 13% |
| 24 hours | Graduated | 10160 | -28% | -61% | 17% |
| 24 hours | Still bonding | 2923 | +1000% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4539 | -11% | -17% | 30% |
| 1 hour | Not copycat | 9269 | -27% | -35% | 23% |
| 6 hours | Copycat | 4524 | -25% | -41% | 22% |
| 6 hours | Not copycat | 9135 | -39% | -61% | 18% |
| 24 hours | Copycat | 4389 | -32% | -67% | 12% |
| 24 hours | Not copycat | 8698 | +320% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5987 | -17% | -28% | +265% | -58% | -41% | -77% |
| skip: only … top traders still holding | 4590 | -41% | -61% | -52% | -78% | -53% | -86% |
| skip: top traders already selling | 4197 | -18% | -39% | -35% | -67% | +806% | -81% |
| skip: coin is … min old | 2768 | -4% | -8% | -13% | -23% | -25% | -48% |
| skip: market cap $… outside range | 1315 | -6% | -2% | -11% | -8% | -16% | -24% |
| skip: liquidity only $… | 839 | -40% | -100% | -55% | -100% | -26% | -100% |
| skip: no DEX Screener price yet | 598 | - | - | - | - | - | - |
| skip: top traders only bought $… | 513 | -19% | -6% | -23% | -13% | -29% | -37% |
| skip: already holding it | 117 | +5% | -29% | -19% | -55% | +6% | -85% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -78% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
