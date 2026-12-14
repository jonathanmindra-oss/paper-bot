# Coin tracker

Updated 2026-12-14 22:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10917 (each once, at first sight)
- Scam filter: 7891 pass, 3026 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3410 | 3404 | -14% | -2% | 3367 | -24% | -9% | 3298 | -28% | -18% | 17% of 3404 | +27114% |
| soltracker | 6487 | 6457 | -19% | -51% | 6306 | -31% | -60% | 5982 | -37% | -65% | 15% of 6460 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10917 | 10877 | -16% | -32% | 10690 | -28% | -54% | 10299 | -34% | -59% | 18% of 10884 | +8607% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3026 | 3013 | -11% | -16% | 2942 | -37% | -56% | 2785 | -38% | -63% | 23% of 3014 | +31055% |
| pass | 7891 | 7864 | -18% | -36% | 7748 | -25% | -53% | 7514 | -32% | -59% | 16% of 7870 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7642 | 7611 | -20% | -50% | 7451 | -32% | -61% | 7113 | -38% | -65% | 17% of 7615 | +102% |
| yes | 3275 | 3266 | -8% | -1% | 3239 | -19% | -4% | 3186 | -24% | -10% | 21% of 3269 | +28179% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7481 | 7447 | -17% | -46% | 7297 | -30% | -58% | 6975 | -36% | -63% | 19% of 7454 | +101% |
| yes | 3410 | 3404 | -14% | -2% | 3367 | -24% | -9% | 3298 | -28% | -18% | 17% of 3404 | +27114% |
