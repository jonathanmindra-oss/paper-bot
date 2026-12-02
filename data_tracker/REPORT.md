# Coin tracker

Updated 2026-12-02 19:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3015 (each once, at first sight)
- Scam filter: 2107 pass, 908 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 394 | 386 | -4% | -31% | 347 | -43% | -56% | 246 | -47% | -66% | 33% of 390 | +71% |
| jup_trend | 1521 | 1509 | -7% | -0% | 1454 | -10% | -2% | 1235 | -12% | -1% | 8% of 1509 | +62699% |
| soltracker | 1192 | 1181 | -9% | -47% | 1063 | -9% | -58% | 775 | -38% | -62% | 12% of 1181 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3015 | 2986 | -8% | -4% | 2782 | -12% | -15% | 2197 | -24% | -20% | 12% of 2990 | +32826% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 908 | 904 | +2% | -1% | 850 | -18% | -3% | 694 | -17% | -5% | 15% of 904 | +107271% |
| pass | 2107 | 2082 | -13% | -8% | 1932 | -10% | -23% | 1503 | -27% | -32% | 11% of 2086 | +74% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1482 | 1464 | -11% | -49% | 1318 | -17% | -60% | 963 | -42% | -64% | 15% of 1465 | +120% |
| yes | 1533 | 1522 | -6% | -0% | 1464 | -8% | -1% | 1234 | -10% | -1% | 10% of 1525 | +62271% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1494 | 1477 | -9% | -45% | 1328 | -15% | -57% | 962 | -39% | -61% | 17% of 1481 | +120% |
| yes | 1521 | 1509 | -7% | -0% | 1454 | -10% | -2% | 1235 | -12% | -1% | 8% of 1509 | +62699% |
