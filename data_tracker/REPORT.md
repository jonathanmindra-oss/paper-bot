# Coin tracker

Updated 2026-12-11 16:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 8999 (each once, at first sight)
- Scam filter: 6630 pass, 2369 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3026 | 3019 | -14% | -2% | 3001 | -22% | -7% | 2854 | -25% | -12% | 16% of 3019 | +30410% |
| soltracker | 4935 | 4911 | -17% | -50% | 4840 | -29% | -60% | 4458 | -33% | -64% | 15% of 4914 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 8999 | 8964 | -15% | -25% | 8875 | -26% | -51% | 8359 | -30% | -57% | 18% of 8971 | +10346% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2369 | 2359 | -7% | -6% | 2338 | -34% | -47% | 2215 | -34% | -57% | 22% of 2360 | +39045% |
| pass | 6630 | 6605 | -17% | -32% | 6537 | -23% | -51% | 6144 | -29% | -57% | 16% of 6611 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6008 | 5980 | -18% | -49% | 5903 | -30% | -60% | 5482 | -34% | -64% | 17% of 5984 | +101% |
| yes | 2991 | 2984 | -8% | -1% | 2972 | -18% | -4% | 2877 | -22% | -9% | 20% of 2987 | +30703% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 5947 | 5919 | -15% | -42% | 5848 | -28% | -57% | 5479 | -33% | -62% | 19% of 5926 | +100% |
| yes | 3026 | 3019 | -14% | -2% | 3001 | -22% | -7% | 2854 | -25% | -12% | 16% of 3019 | +30410% |
