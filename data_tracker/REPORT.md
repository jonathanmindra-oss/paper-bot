# Coin tracker

Updated 2026-12-14 21:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10886 (each once, at first sight)
- Scam filter: 7872 pass, 3014 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3406 | 3398 | -14% | -2% | 3361 | -24% | -9% | 3298 | -28% | -18% | 17% of 3398 | +27162% |
| soltracker | 6460 | 6443 | -19% | -51% | 6302 | -31% | -60% | 5966 | -37% | -65% | 15% of 6446 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10886 | 10858 | -16% | -32% | 10680 | -28% | -54% | 10283 | -33% | -59% | 18% of 10865 | +8615% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3014 | 3007 | -11% | -16% | 2938 | -36% | -56% | 2779 | -38% | -63% | 23% of 3008 | +31097% |
| pass | 7872 | 7851 | -18% | -36% | 7742 | -25% | -53% | 7504 | -32% | -59% | 16% of 7857 | +82% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7615 | 7596 | -20% | -50% | 7445 | -32% | -61% | 7097 | -38% | -65% | 17% of 7600 | +102% |
| yes | 3271 | 3262 | -8% | -1% | 3235 | -19% | -4% | 3186 | -24% | -10% | 21% of 3265 | +28214% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7454 | 7434 | -17% | -46% | 7293 | -30% | -58% | 6959 | -36% | -63% | 19% of 7441 | +101% |
| yes | 3406 | 3398 | -14% | -2% | 3361 | -24% | -9% | 3298 | -28% | -18% | 17% of 3398 | +27162% |
