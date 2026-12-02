# Coin tracker

Updated 2026-12-02 19:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2992 (each once, at first sight)
- Scam filter: 2088 pass, 904 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 392 | 383 | -3% | -29% | 341 | -42% | -55% | 238 | -47% | -66% | 33% of 387 | +70% |
| jup_trend | 1510 | 1496 | -7% | -0% | 1450 | -10% | -2% | 1221 | -11% | -1% | 8% of 1496 | +62871% |
| soltracker | 1181 | 1151 | -9% | -47% | 1052 | -9% | -58% | 754 | -38% | -62% | 12% of 1151 | +130% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2992 | 2941 | -8% | -3% | 2762 | -12% | -14% | 2154 | -23% | -19% | 12% of 2945 | +33063% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 904 | 893 | +2% | -1% | 844 | -18% | -3% | 686 | -17% | -4% | 15% of 893 | +108033% |
| pass | 2088 | 2048 | -12% | -7% | 1918 | -10% | -22% | 1468 | -26% | -31% | 11% of 2052 | +73% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1467 | 1432 | -11% | -48% | 1301 | -16% | -60% | 934 | -41% | -64% | 14% of 1433 | +120% |
| yes | 1525 | 1509 | -6% | -0% | 1461 | -8% | -1% | 1220 | -10% | -1% | 10% of 1512 | +62398% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 1482 | 1445 | -9% | -44% | 1312 | -14% | -57% | 933 | -39% | -62% | 16% of 1449 | +120% |
| yes | 1510 | 1496 | -7% | -0% | 1450 | -10% | -2% | 1221 | -11% | -1% | 8% of 1496 | +62871% |
