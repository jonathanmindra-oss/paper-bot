# Paper-trading scoreboard

Updated 2026-12-21 15:40 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $10.69 (-89.3%) = cash $8.31 + open coins $2.38 (started $100.00)
- Closed trades: 292 | wins 75 | open 1
- Profit: -$89.69 | average win +$3.91 | average loss -$1.77
- Profit without the single best trade: -$102.33
- How trades ended: stop loss 215, take profit 73, time limit 4

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| PSC | 12-21 15:35 | $2.00 | +20% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-21 01:30 | OPENFACE | -$1.37 | stop loss (-68%) |
| 12-21 01:49 | PABLITO | -$1.91 | stop loss (-96%) |
| 12-21 03:05 | Orbit | -$1.65 | stop loss (-82%) |
| 12-21 04:29 | bork | -$0.97 | stop loss (-47%) |
| 12-21 06:05 | BETKOIN | -$1.16 | stop loss (-57%) |
| 12-21 07:05 | SIGIL | -$0.88 | stop loss (-43%) |
| 12-21 07:25 | VIBE | -$1.77 | stop loss (-88%) |
| 12-21 07:40 | Timothée | +$2.04 | take profit (+106%) |
| 12-21 13:25 | ROBODATA | -$0.84 | stop loss (-41%) |
| 12-21 14:40 | AREYOUGAY | -$1.14 | stop loss (-56%) |

**Alert scorecard** (15162 FOMO alerts logged, 293 bought; 5929 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 13684 | -21% | -28% | 26% | +3% | -22% |
| 6 hours | 13563 | -34% | -54% | 19% | -23% | -34% |
| 24 hours | 12979 | +204% | -72% | 15% | -13% | +209% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 15 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 5302 | -11% | -18% | 29% |
| 1 hour | Not trending | 8367 | -28% | -39% | 23% |
| 1 hour | Graduated | 10617 | -10% | -16% | 30% |
| 1 hour | Still bonding | 3063 | -61% | -100% | 10% |
| 6 hours | Trending | 5249 | -26% | -41% | 21% |
| 6 hours | Not trending | 8299 | -39% | -63% | 18% |
| 6 hours | Graduated | 10518 | -25% | -38% | 23% |
| 6 hours | Still bonding | 3041 | -67% | -100% | 7% |
| 24 hours | Trending | 5019 | -27% | -64% | 17% |
| 24 hours | Not trending | 7951 | +350% | -77% | 13% |
| 24 hours | Graduated | 10068 | -27% | -61% | 17% |
| 24 hours | Still bonding | 2907 | +1006% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 4533 | -11% | -17% | 30% |
| 1 hour | Not copycat | 9151 | -27% | -36% | 23% |
| 6 hours | Copycat | 4480 | -25% | -41% | 22% |
| 6 hours | Not copycat | 9083 | -39% | -61% | 18% |
| 24 hours | Copycat | 4376 | -32% | -66% | 12% |
| 24 hours | Not copycat | 8603 | +324% | -76% | 16% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 5929 | -17% | -28% | +267% | -58% | -44% | -77% |
| skip: only … top traders still holding | 4542 | -41% | -62% | -52% | -79% | -53% | -86% |
| skip: top traders already selling | 4169 | -18% | -39% | -35% | -67% | +811% | -81% |
| skip: coin is … min old | 2736 | -4% | -8% | -13% | -23% | -25% | -47% |
| skip: market cap $… outside range | 1304 | -5% | -2% | -11% | -8% | -16% | -23% |
| skip: liquidity only $… | 833 | -41% | -100% | -56% | -100% | -25% | -100% |
| skip: no DEX Screener price yet | 590 | - | - | - | - | - | - |
| skip: top traders only bought $… | 508 | -19% | -6% | -23% | -13% | -29% | -37% |
| skip: already holding it | 113 | +5% | -31% | -19% | -55% | +7% | -86% |
| skip: bought it recently | 32 | -3% | -30% | -39% | -52% | -45% | -78% |
| skip: already up …% since the alert | 28 | -16% | -37% | -68% | -76% | -84% | -92% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |
| skip: coin launch time unknown | 6 | -40% | -39% | -48% | -49% | -58% | -62% |

## Coinbase trend rules

- Not started yet.
