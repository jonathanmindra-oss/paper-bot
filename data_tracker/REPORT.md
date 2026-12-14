# Coin tracker

Updated 2026-12-14 21:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10904 (each once, at first sight)
- Scam filter: 7882 pass, 3022 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3407 | 3400 | -14% | -2% | 3366 | -24% | -9% | 3298 | -28% | -18% | 17% of 3400 | +27122% |
| soltracker | 6477 | 6443 | -19% | -51% | 6306 | -31% | -60% | 5982 | -37% | -65% | 15% of 6446 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10904 | 10860 | -16% | -32% | 10689 | -28% | -54% | 10299 | -34% | -59% | 18% of 10867 | +8608% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3022 | 3008 | -11% | -16% | 2942 | -37% | -56% | 2785 | -38% | -63% | 23% of 3009 | +31055% |
| pass | 7882 | 7852 | -18% | -36% | 7747 | -25% | -53% | 7514 | -32% | -59% | 16% of 7858 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7632 | 7597 | -20% | -50% | 7450 | -32% | -61% | 7113 | -38% | -65% | 17% of 7601 | +102% |
| yes | 3272 | 3263 | -8% | -1% | 3239 | -19% | -4% | 3186 | -24% | -10% | 21% of 3266 | +28179% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7471 | 7434 | -17% | -46% | 7297 | -30% | -58% | 6975 | -36% | -63% | 19% of 7441 | +101% |
| yes | 3407 | 3400 | -14% | -2% | 3366 | -24% | -9% | 3298 | -28% | -18% | 17% of 3400 | +27122% |
