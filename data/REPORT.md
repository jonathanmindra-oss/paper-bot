# Paper-trading scoreboard

Updated 2027-01-02 01:45 UTC. Fake money only.

## Meme coins (copying FOMO top traders)

- Account value: $52.01 (-48.0%) = cash $52.01 + open coins $0.00 (started $100.00)
- Closed trades: 28 | wins 5 | open 0
- Profit: -$47.99 | average win +$9.02 | average loss -$4.05
- Profit without the single best trade: -$72.44
- How trades ended: stop loss 21, take profit 4, time limit 3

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

**Alert scorecard** (10021 FOMO alerts logged, 28 bought; 6166 'skip: under 2 FOMO traders' left out of this table and the Jupiter tags so earlier numbers stay comparable). Price change after the bot saw each alert, before fees:

| After | Alerts | Average | Median | Went up | Bought ones avg | Skipped ones avg |
|---|---|---|---|---|---|---|
| 1 hour | 9259 | -16% | -16% | 30% | -30% | -16% |
| 6 hours | 9084 | +24% | -37% | 22% | -57% | +24% |
| 24 hours | 8858 | +27% | -60% | 19% | -70% | +28% |

Fees + slippage on a $10 paper trade cost about 3% round trip, so alerts need to beat that. If the average is up but the median is down, a few big winners are carrying it and most alerts lose.

**Jupiter tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 6 alerts with no trending tag, 4 with no graduation tag. Graduated includes coins that never had a launchpad / bonding curve.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Trending | 4054 | -10% | -13% | 31% |
| 1 hour | Not trending | 5200 | -21% | -20% | 29% |
| 1 hour | Graduated | 7913 | -10% | -12% | 32% |
| 1 hour | Still bonding | 1342 | -57% | -100% | 14% |
| 6 hours | Trending | 3981 | -25% | -32% | 23% |
| 6 hours | Not trending | 5098 | +62% | -43% | 21% |
| 6 hours | Graduated | 7750 | +40% | -30% | 24% |
| 6 hours | Still bonding | 1330 | -66% | -100% | 11% |
| 24 hours | Trending | 3879 | -23% | -54% | 20% |
| 24 hours | Not trending | 4974 | +67% | -64% | 17% |
| 24 hours | Graduated | 7549 | +43% | -53% | 20% |
| 24 hours | Still bonding | 1305 | -65% | -100% | 9% |

**Copycat tags** (same price-change math, also leaving out 'skip: under 2 FOMO traders'). Left out: 0 alerts with no copycat tag. A coin is a copycat if another alert in the 24 hours before it used the same ticker with a different mint; the earlier original stays no, because that later same-ticker alert had not happened yet.

| After | Group | Alerts | Average | Median | Went up |
|---|---|---|---|---|---|
| 1 hour | Copycat | 1718 | -3% | -10% | 34% |
| 1 hour | Not copycat | 7541 | -19% | -18% | 29% |
| 6 hours | Copycat | 1698 | -21% | -29% | 22% |
| 6 hours | Not copycat | 7386 | +34% | -40% | 22% |
| 24 hours | Copycat | 1659 | -37% | -60% | 12% |
| 24 hours | Not copycat | 7199 | +42% | -60% | 20% |

**Skipped alerts by reason** (same price-change math; reasons with changing numbers are grouped).

| Reason | Count | 1h avg | 1h med | 6h avg | 6h med | 24h avg | 24h med |
|---|---|---|---|---|---|---|---|
| skip: under … FOMO traders | 6166 | -7% | -10% | -18% | -29% | -28% | -55% |
| skip: top traders already selling | 2454 | -14% | -30% | -37% | -60% | -48% | -78% |
| skip: only … top traders still holding | 2433 | -28% | -34% | -38% | -59% | -41% | -76% |
| skip: liquidity only $… | 1706 | -27% | -39% | -42% | -64% | -1% | -71% |
| skip: coin is … min old | 1610 | -2% | -6% | -11% | -17% | -18% | -41% |
| skip: market cap $… outside range | 1096 | -3% | -2% | +444% | -5% | +452% | -16% |
| skip: no DEX Screener price yet | 348 | - | - | - | - | - | - |
| skip: top traders only bought $… | 309 | -11% | -3% | -12% | -8% | -16% | -19% |
| skip: already holding it | 20 | -14% | -19% | -45% | -52% | -52% | -79% |
| skip: coin launch time unknown | 9 | +19% | +22% | +44% | +62% | +105% | +21% |
| skip: already up …% since the alert | 3 | -17% | -66% | -70% | -70% | -88% | -86% |
| skip: bought it recently | 3 | -12% | -10% | -53% | -49% | -90% | -92% |
| skip: big-name copycat (…) | 2 | +5% | +5% | +355% | +355% | - | - |

## Coinbase trend rules

- Started 2026-11-29 with $50.00
- Trend rules: $50.00 (+0.0%)
- Buy and hold: $42.30 (-15.4%)
- Holding: cash only

Last year's replay of the trend rules: see BACKTEST.md
