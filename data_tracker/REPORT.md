# Coin tracker

Updated 2026-12-15 07:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 11124 (each once, at first sight)
- Scam filter: 8028 pass, 3096 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3457 | 3449 | -14% | -2% | 3428 | -25% | -10% | 3329 | -28% | -18% | 18% of 3449 | +26632% |
| soltracker | 6648 | 6633 | -19% | -51% | 6542 | -31% | -60% | 6163 | -36% | -65% | 16% of 6637 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 11124 | 11097 | -16% | -33% | 10986 | -29% | -54% | 10510 | -33% | -60% | 18% of 11105 | +8377% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 3096 | 3087 | -11% | -17% | 3048 | -37% | -57% | 2878 | -39% | -63% | 23% of 3088 | +29978% |
| pass | 8028 | 8010 | -19% | -37% | 7938 | -25% | -54% | 7632 | -31% | -59% | 16% of 8017 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7812 | 7795 | -20% | -51% | 7701 | -32% | -61% | 7299 | -37% | -65% | 17% of 7800 | +101% |
| yes | 3312 | 3302 | -8% | -1% | 3285 | -20% | -5% | 3211 | -24% | -11% | 21% of 3305 | +27786% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7641 | 7622 | -17% | -46% | 7532 | -30% | -58% | 7155 | -35% | -63% | 19% of 7630 | +100% |
| yes | 3457 | 3449 | -14% | -2% | 3428 | -25% | -10% | 3329 | -28% | -18% | 18% of 3449 | +26632% |
