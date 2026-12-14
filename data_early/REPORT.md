# Paper-trading scoreboard

Updated 2026-12-14 09:30 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $31.86 (-68.1%) = cash $27.12 + open coins $4.74 (started $100.00)
- Closed trades: 179 | wins 47 | open 2
- Profit: -$68.88 | average win +$4.38 | average loss -$2.08
- Profit without the single best trade: -$81.52
- How trades ended: stop loss 131, take profit 46, time limit 2

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| RUNEX | 12-14 02:25 | $2.00 | +23% |
| snowball | 12-14 09:00 | $2.00 | +15% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-13 20:45 | STARKY | -$1.30 | stop loss (-64%) |
| 12-13 23:55 | LIVING | -$0.85 | stop loss (-41%) |
| 12-13 23:35 | Accord | -$1.62 | stop loss (-80%) |
| 12-14 01:45 | Calypshit | +$2.16 | take profit (+112%) |
| 12-14 03:00 | ANIME | +$2.41 | take profit (+125%) |
| 12-14 03:05 | CHESHIRE | -$0.96 | stop loss (-47%) |
| 12-14 05:10 | Thingy-Bob | -$0.86 | stop loss (-42%) |
| 12-14 05:35 | ECHO | +$2.13 | take profit (+110%) |
| 12-14 06:20 | INSCRIBE | -$1.56 | stop loss (-78%) |
| 12-14 07:40 | RUNE | +$2.60 | take profit (+134%) |

**Alert scorecard** (9248 FOMO alerts logged, 181 bought; 3430 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8325 | -23% | -30% | 26% | +10% | -24% |
| 6 hours | 8162 | -37% | -56% | 19% | -32% | -37% |
| 24 hours | 7539 | -43% | -75% | 13% | -22% | -43% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 4 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3260 | -13% | -18% | 29% |
| 1 hour | Not trending | 5061 | -29% | -42% | 23% |
| 1 hour | Graduated | 6369 | -12% | -17% | 30% |
| 1 hour | Still bonding | 1952 | -59% | -100% | 10% |
| 6 hours | Trending | 3219 | -31% | -44% | 20% |
| 6 hours | Not trending | 4939 | -41% | -65% | 18% |
| 6 hours | Graduated | 6299 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1859 | -64% | -100% | 8% |
| 24 hours | Trending | 2999 | -38% | -69% | 14% |
| 24 hours | Not trending | 4536 | -46% | -79% | 12% |
| 24 hours | Graduated | 5878 | -35% | -65% | 15% |
| 24 hours | Still bonding | 1657 | -70% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 2932 | -11% | -17% | 31% |
| 1 hour | Not copycat | 5393 | -29% | -40% | 23% |
| 6 hours | Copycat | 2885 | -27% | -41% | 23% |
| 6 hours | Not copycat | 5277 | -42% | -65% | 17% |
| 24 hours | Copycat | 2707 | -31% | -70% | 12% |
| 24 hours | Not copycat | 4832 | -49% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3430 | -18% | -32% | +483% | -68% | -44% | -85% |
| skip: only … top traders still holding | 2827 | -41% | -64% | -51% | -79% | -53% | -86% |
| skip: top traders already selling | 2560 | -24% | -41% | -43% | -68% | -55% | -82% |
| skip: coin is … min old | 1578 | -3% | -9% | -15% | -26% | -26% | -53% |
| skip: market cap $… outside range | 822 | -4% | -1% | -10% | -6% | -12% | -17% |
| skip: liquidity only $… | 486 | -32% | -100% | -52% | -100% | -51% | -100% |
| skip: no DEX Screener price yet | 359 | - | - | - | - | - | - |
| skip: top traders only bought $… | 322 | -21% | -5% | -23% | -9% | -30% | -32% |
| skip: already holding it | 65 | +15% | -31% | -47% | -75% | +2% | -88% |
| skip: already up …% since the alert | 20 | -12% | -44% | -75% | -84% | -90% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -57% | -68% | -71% | -85% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
