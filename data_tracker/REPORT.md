# Coin tracker

Updated 2026-12-12 08:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9405 (each once, at first sight)
- Scam filter: 6936 pass, 2469 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3128 | 3121 | -14% | -2% | 3095 | -23% | -8% | 2991 | -27% | -14% | 16% of 3121 | +29490% |
| soltracker | 5244 | 5230 | -17% | -50% | 5143 | -30% | -60% | 4817 | -34% | -64% | 15% of 5233 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9405 | 9381 | -15% | -27% | 9269 | -27% | -52% | 8842 | -31% | -58% | 18% of 9388 | +9911% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2469 | 2463 | -7% | -6% | 2435 | -34% | -50% | 2329 | -35% | -59% | 23% of 2464 | +37495% |
| pass | 6936 | 6918 | -18% | -33% | 6834 | -24% | -52% | 6513 | -30% | -58% | 16% of 6924 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6342 | 6325 | -19% | -49% | 6231 | -31% | -60% | 5879 | -35% | -65% | 17% of 6329 | +100% |
| yes | 3063 | 3056 | -8% | -1% | 3038 | -18% | -4% | 2963 | -23% | -9% | 20% of 3059 | +30038% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6251 | 6234 | -16% | -43% | 6148 | -29% | -57% | 5825 | -34% | -62% | 19% of 6241 | +99% |
| yes | 3128 | 3121 | -14% | -2% | 3095 | -23% | -8% | 2991 | -27% | -14% | 16% of 3121 | +29490% |
