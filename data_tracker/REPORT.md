# Coin tracker

Updated 2026-12-13 15:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10117 (each once, at first sight)
- Scam filter: 7397 pass, 2720 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3276 | 3272 | -14% | -2% | 3258 | -24% | -9% | 3154 | -27% | -16% | 17% of 3272 | +28018% |
| soltracker | 5815 | 5789 | -17% | -50% | 5715 | -31% | -60% | 5344 | -36% | -65% | 15% of 5792 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10117 | 10083 | -15% | -30% | 9996 | -28% | -53% | 9524 | -32% | -59% | 18% of 10090 | +9197% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2720 | 2710 | -8% | -10% | 2682 | -36% | -55% | 2511 | -37% | -60% | 23% of 2711 | +34056% |
| pass | 7397 | 7373 | -18% | -35% | 7314 | -25% | -53% | 7013 | -31% | -58% | 17% of 7379 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6945 | 6918 | -19% | -50% | 6844 | -32% | -61% | 6449 | -37% | -65% | 17% of 6922 | +101% |
| yes | 3172 | 3165 | -8% | -1% | 3152 | -19% | -4% | 3075 | -23% | -10% | 21% of 3168 | +28955% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6815 | 6785 | -16% | -45% | 6712 | -30% | -58% | 6344 | -35% | -62% | 19% of 6792 | +100% |
| yes | 3276 | 3272 | -14% | -2% | 3258 | -24% | -9% | 3154 | -27% | -16% | 17% of 3272 | +28018% |
