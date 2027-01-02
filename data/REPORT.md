# Paper-trading scoreboard

Updated 2027-01-02 18:05 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $50.61 (-49.4%) = cash $46.81 + open coins $3.80 (started $100.00)
- Closed trades: 28 | wins 5 | open 1
- Profit: -$47.99 | average win +$9.02 | average loss -$4.05
- Profit without the single best trade: -$72.44
- How trades ended: stop loss 21, take profit 4, time limit 3

| Holding | Bought (UTC) | In | Now |
|---|---|---|---|
| BP7 | 01-02 17:50 | $5.20 | -27% |

| Sold (UTC) | Coin | P&L | Why |
|---|---|---|---|
| 12-16 01:15 | ANIMAKER | -$3.49 | stop loss (-49%) |
| 12-16 02:25 | MIMI | -$6.12 | stop loss (-92%) |
| 12-16 22:25 | REVV | -$2.82 | stop loss (-46%) |
| 12-16 23:15 | XingXing | -$5.26 | stop loss (-91%) |
| 12-20 18:50 | RUNES | +$5.97 | take profit (+120%) |
| 12-25 16:10 | KEKIUS | -$2.93 | stop loss (-50%) |
| 12-27 00:25 | DmGzd5vT | -$2.90 | stop loss (-52%) |
| 12-27 19:50 | CONK | -$2.67 | stop loss (-50%) |
| 12-30 04:10 | PS3 | -$2.11 | stop loss (-42%) |
| 01-01 21:00 | Hemmy | +$4.91 | take profit (+108%) |

**Alert scorecard** (10346 FOMO alerts logged, 29 bought; 6349 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9555 | -16% | -16% | 30% | -30% | -16% |
| 6 hours | 9457 | +22% | -38% | 22% | -56% | +22% |
| 24 hours | 9029 | +26% | -60% | 18% | -70% | +27% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 6 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4173 | -10% | -13% | 31% |
| 1 hour | Not trending | 5377 | -21% | -20% | 29% |
| 1 hour | Graduated | 8173 | -10% | -12% | 32% |
| 1 hour | Still bonding | 1378 | -57% | -100% | 14% |
| 6 hours | Trending | 4125 | -25% | -32% | 23% |
| 6 hours | Not trending | 5327 | +58% | -44% | 21% |
| 6 hours | Graduated | 8083 | +37% | -31% | 24% |
| 6 hours | Still bonding | 1370 | -66% | -100% | 11% |
| 24 hours | Trending | 3948 | -23% | -54% | 20% |
| 24 hours | Not trending | 5076 | +65% | -64% | 17% |
| 24 hours | Graduated | 7697 | +42% | -53% | 20% |
| 24 hours | Still bonding | 1328 | -63% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1762 | -3% | -10% | 34% |
| 1 hour | Not copycat | 7793 | -20% | -18% | 29% |
| 6 hours | Copycat | 1749 | -21% | -31% | 22% |
| 6 hours | Not copycat | 7708 | +32% | -40% | 22% |
| 24 hours | Copycat | 1677 | -37% | -60% | 12% |
| 24 hours | Not copycat | 7352 | +41% | -60% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6349 | -7% | -11% | -18% | -29% | -29% | -56% |
| skip: top traders already selling | 2543 | -14% | -30% | -37% | -60% | -47% | -78% |
| skip: only … top traders still holding | 2534 | -29% | -34% | -39% | -59% | -40% | -75% |
| skip: liquidity only $… | 1765 | -27% | -39% | -41% | -63% | -2% | -72% |
| skip: coin is … min old | 1656 | -2% | -6% | -11% | -17% | -19% | -42% |
| skip: market cap $… outside range | 1120 | -3% | -2% | +427% | -5% | +439% | -16% |
| skip: no DEX Screener price yet | 349 | - | - | - | - | - | - |
| skip: top traders only bought $… | 311 | -10% | -3% | -13% | -8% | -17% | -21% |
| skip: already holding it | 21 | -14% | -19% | -43% | -51% | -52% | -79% |
| skip: coin launch time unknown | 10 | +16% | +20% | +44% | +62% | +105% | +21% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |
| skip: big-name copycat (…) | 2 | +5% | +5% | +355% | +355% | +301% | +301% |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $41.85 (-16.3%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
