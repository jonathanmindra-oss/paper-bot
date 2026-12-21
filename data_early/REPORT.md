# Paper-trading scoreboard

Updated 2026-12-21 18:35 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $9.70 (-90.3%) = cash $3.27 + open coins $6.43 (started $100.00)
- Closed trades: 293 | wins 75 | open 3
- Profit: -$90.73 | average win +$3.91 | average loss -$1.76
- Profit without the single best trade: -$103.37
- How trades ended: stop loss 216, take profit 73, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| perc | 12-21 17:50 | $2.00 | +14% |
| Inked | 12-21 18:25 | $2.00 | -15% |
| GRAB | 12-21 18:30 | $2.00 | +24% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-21 01:49 | PABLITO | -$1.91 | stop loss (-96%) |
| 12-21 03:05 | Orbit | -$1.65 | stop loss (-82%) |
| 12-21 04:29 | bork | -$0.97 | stop loss (-47%) |
| 12-21 06:05 | BETKOIN | -$1.16 | stop loss (-57%) |
| 12-21 07:05 | SIGIL | -$0.88 | stop loss (-43%) |
| 12-21 07:25 | VIBE | -$1.77 | stop loss (-88%) |
| 12-21 07:40 | Timothée | +$2.04 | take profit (+106%) |
| 12-21 13:25 | ROBODATA | -$0.84 | stop loss (-41%) |
| 12-21 14:40 | AREYOUGAY | -$1.14 | stop loss (-56%) |
| 12-21 16:05 | PSC | -$1.04 | stop loss (-51%) |

**Alert scorecard** (15269 FOMO alerts logged, 296 bought; 5978 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 13770 | -21% | -28% | 25% | +3% | -22% |
| 6 hours | 13642 | -34% | -53% | 19% | -23% | -34% |
| 24 hours | 13078 | +202% | -72% | 15% | -13% | +207% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 15 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5338 | -11% | -18% | 29% |
| 1 hour | Not trending | 8417 | -28% | -39% | 23% |
| 1 hour | Graduated | 10684 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3082 | -60% | -100% | 10% |
| 6 hours | Trending | 5284 | -26% | -41% | 21% |
| 6 hours | Not trending | 8343 | -39% | -63% | 18% |
| 6 hours | Graduated | 10582 | -25% | -38% | 22% |
| 6 hours | Still bonding | 3056 | -67% | -100% | 7% |
| 24 hours | Trending | 5067 | -27% | -64% | 17% |
| 24 hours | Not trending | 8002 | +347% | -78% | 13% |
| 24 hours | Graduated | 10151 | -28% | -61% | 17% |
| 24 hours | Still bonding | 2923 | +1000% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4535 | -11% | -17% | 30% |
| 1 hour | Not copycat | 9235 | -27% | -35% | 23% |
| 6 hours | Copycat | 4519 | -25% | -41% | 22% |
| 6 hours | Not copycat | 9123 | -39% | -61% | 18% |
| 24 hours | Copycat | 4386 | -32% | -66% | 12% |
| 24 hours | Not copycat | 8692 | +320% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5978 | -17% | -28% | +266% | -58% | -42% | -77% |
| skip: only … top traders still holding | 4573 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 4190 | -18% | -39% | -35% | -67% | +806% | -81% |
| skip: coin is … min old | 2763 | -4% | -8% | -13% | -23% | -25% | -48% |
| skip: market cap $… outside range | 1313 | -6% | -2% | -11% | -8% | -16% | -24% |
| skip: liquidity only $… | 838 | -40% | -100% | -55% | -100% | -26% | -100% |
| skip: no DEX Screener price yet | 593 | - | - | - | - | - | - |
| skip: top traders only bought $… | 513 | -19% | -6% | -23% | -13% | -29% | -37% |
| skip: already holding it | 116 | +5% | -31% | -19% | -55% | +6% | -85% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -78% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
