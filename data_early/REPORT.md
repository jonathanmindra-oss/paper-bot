# Paper-trading scoreboard

Updated 2026-12-14 19:50 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $41.67 (-58.3%) = cash $41.67 + open coins $0.00 (started $100.00)
- Closed trades: 188 | wins 52 | open 0
- Profit: -$58.33 | average win +$4.26 | average loss -$2.06
- Profit without the single best trade: -$70.97
- How trades ended: stop loss 135, take profit 51, time limit 2

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-14 06:20 | INSCRIBE | -$1.56 | stop loss (-78%) |
| 12-14 07:40 | RUNE | +$2.60 | take profit (+134%) |
| 12-14 09:40 | snowball | +$1.93 | take profit (+101%) |
| 12-14 12:25 | Inscribe | +$2.63 | take profit (+128%) |
| 12-14 15:10 | SEALED | -$0.96 | stop loss (-41%) |
| 12-14 15:20 | BDOG | -$1.10 | stop loss (-49%) |
| 12-14 15:35 | BDOG | +$2.61 | take profit (+125%) |
| 12-14 16:30 | Bobcoin | -$1.60 | stop loss (-68%) |
| 12-14 17:20 | OCAT | +$6.41 | take profit (+297%) |
| 12-14 18:55 | CBK | -$1.73 | stop loss (-66%) |

**Alert scorecard** (9623 FOMO alerts logged, 188 bought; 3581 'skip: under 1 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 8617 | -23% | -30% | 26% | +11% | -24% |
| 6 hours | 8449 | -37% | -56% | 19% | -32% | -37% |
| 24 hours | 7822 | +356% | -74% | 13% | -23% | +364% |

Fees + slippage on a $6 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 9 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 3370 | -14% | -19% | 29% |
| 1 hour | Not trending | 5238 | -29% | -41% | 23% |
| 1 hour | Graduated | 6608 | -12% | -17% | 30% |
| 1 hour | Still bonding | 2005 | -60% | -100% | 10% |
| 6 hours | Trending | 3296 | -30% | -44% | 20% |
| 6 hours | Not trending | 5149 | -41% | -65% | 18% |
| 6 hours | Graduated | 6464 | -28% | -41% | 22% |
| 6 hours | Still bonding | 1981 | -65% | -100% | 8% |
| 24 hours | Trending | 3114 | -38% | -69% | 14% |
| 24 hours | Not trending | 4704 | +617% | -78% | 13% |
| 24 hours | Graduated | 6090 | -36% | -64% | 15% |
| 24 hours | Still bonding | 1728 | +1737% | -100% | 7% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 1 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 3029 | -12% | -17% | 31% |
| 1 hour | Not copycat | 5588 | -29% | -40% | 23% |
| 6 hours | Copycat | 2983 | -28% | -42% | 23% |
| 6 hours | Not copycat | 5466 | -42% | -66% | 17% |
| 24 hours | Copycat | 2776 | -31% | -69% | 12% |
| 24 hours | Not copycat | 5046 | +569% | -78% | 14% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 3581 | -18% | -32% | +466% | -67% | -44% | -85% |
| skip: only … top traders still holding | 2920 | -42% | -64% | -52% | -80% | -52% | -86% |
| skip: top traders already selling | 2680 | -25% | -41% | -43% | -69% | +1360% | -82% |
| skip: coin is … min old | 1635 | -4% | -9% | -16% | -26% | -27% | -53% |
| skip: market cap $… outside range | 853 | -4% | -1% | -10% | -6% | -12% | -18% |
| skip: liquidity only $… | 502 | -33% | -100% | -52% | -100% | -52% | -100% |
| skip: no DEX Screener price yet | 395 | - | - | - | - | - | - |
| skip: top traders only bought $… | 334 | -21% | -6% | -22% | -9% | -31% | -33% |
| skip: already holding it | 68 | +13% | -32% | -48% | -71% | -3% | -88% |
| skip: already up …% since the alert | 20 | -12% | -44% | -75% | -84% | -90% | -94% |
| skip: bought it recently | 20 | -19% | -42% | -57% | -68% | -71% | -83% |
| skip: big-name copycat (…) | 8 | -39% | -67% | -90% | -91% | -87% | -95% |

## Coinbase trend rules

- Not started yet.
