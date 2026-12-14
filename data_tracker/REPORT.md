# Coin tracker

Updated 2026-12-14 03:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10459 (each once, at first sight)
- Scam filter: 7608 pass, 2851 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3317 | 3314 | -14% | -2% | 3298 | -24% | -9% | 3239 | -28% | -17% | 17% of 3314 | +27679% |
| soltracker | 6119 | 6103 | -18% | -51% | 5966 | -32% | -60% | 5639 | -36% | -65% | 16% of 6106 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10459 | 10436 | -16% | -31% | 10283 | -29% | -54% | 9901 | -33% | -59% | 18% of 10443 | +8944% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2851 | 2843 | -9% | -13% | 2779 | -36% | -56% | 2650 | -37% | -62% | 23% of 2844 | +32872% |
| pass | 7608 | 7593 | -18% | -36% | 7504 | -26% | -53% | 7251 | -31% | -59% | 16% of 7599 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7252 | 7235 | -19% | -51% | 7097 | -33% | -61% | 6767 | -37% | -65% | 17% of 7239 | +101% |
| yes | 3207 | 3201 | -8% | -1% | 3186 | -19% | -4% | 3134 | -24% | -10% | 21% of 3204 | +28647% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7116 | 7096 | -16% | -46% | 6959 | -31% | -58% | 6636 | -35% | -63% | 19% of 7103 | +100% |
| yes | 3317 | 3314 | -14% | -2% | 3298 | -24% | -9% | 3239 | -28% | -17% | 17% of 3314 | +27679% |
