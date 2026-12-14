# Coin tracker

Updated 2026-12-14 19:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10798 (each once, at first sight)
- Scam filter: 7819 pass, 2979 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3389 | 3383 | -14% | -2% | 3351 | -24% | -9% | 3292 | -29% | -18% | 17% of 3383 | +27243% |
| soltracker | 6388 | 6360 | -18% | -51% | 6262 | -30% | -60% | 5917 | -37% | -65% | 16% of 6363 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10798 | 10760 | -16% | -32% | 10630 | -28% | -54% | 10229 | -33% | -59% | 18% of 10767 | +8655% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2979 | 2971 | -10% | -15% | 2923 | -36% | -56% | 2765 | -38% | -63% | 23% of 2972 | +31256% |
| pass | 7819 | 7789 | -18% | -36% | 7707 | -25% | -53% | 7464 | -32% | -59% | 16% of 7795 | +81% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7540 | 7510 | -19% | -50% | 7403 | -32% | -61% | 7048 | -38% | -65% | 17% of 7514 | +101% |
| yes | 3258 | 3250 | -8% | -1% | 3227 | -19% | -4% | 3181 | -24% | -10% | 21% of 3253 | +28284% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7383 | 7351 | -17% | -46% | 7253 | -30% | -58% | 6911 | -36% | -63% | 19% of 7358 | +100% |
| yes | 3389 | 3383 | -14% | -2% | 3351 | -24% | -9% | 3292 | -29% | -18% | 17% of 3383 | +27243% |
