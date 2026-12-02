# Coin tracker

Updated 2026-12-02 20:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 3028 (each once, at first sight)
- Scam filter: 2116 pass, 912 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 394 | 388 | -4% | -31% | 348 | -43% | -56% | 248 | -43% | -66% | 33% of 392 | +71% |
| jup_trend | 1521 | 1510 | -8% | -0% | 1457 | -10% | -2% | 1235 | -12% | -1% | 8% of 1510 | +62569% |
| soltracker | 1205 | 1181 | -9% | -47% | 1067 | -9% | -58% | 775 | -38% | -62% | 12% of 1181 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 3028 | 2988 | -8% | -4% | 2789 | -12% | -15% | 2199 | -23% | -20% | 12% of 2992 | +32744% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 912 | 904 | +2% | -1% | 851 | -18% | -3% | 695 | -16% | -5% | 15% of 904 | +107145% |
| pass | 2116 | 2084 | -13% | -8% | 1938 | -10% | -23% | 1504 | -27% | -32% | 11% of 2088 | +74% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1495 | 1466 | -11% | -49% | 1323 | -17% | -60% | 965 | -41% | -64% | 15% of 1467 | +120% |
| yes | 1533 | 1522 | -6% | -0% | 1466 | -9% | -1% | 1234 | -10% | -1% | 10% of 1525 | +62186% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1507 | 1478 | -9% | -45% | 1332 | -15% | -57% | 964 | -38% | -61% | 17% of 1482 | +119% |
| yes | 1521 | 1510 | -8% | -0% | 1457 | -10% | -2% | 1235 | -12% | -1% | 8% of 1510 | +62569% |
