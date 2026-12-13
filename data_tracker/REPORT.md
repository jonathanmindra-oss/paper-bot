# Coin tracker

Updated 2026-12-13 22:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10321 (each once, at first sight)
- Scam filter: 7528 pass, 2793 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3300 | 3298 | -14% | -2% | 3284 | -24% | -9% | 3202 | -28% | -17% | 17% of 3298 | +27797% |
| soltracker | 5998 | 5965 | -17% | -51% | 5852 | -32% | -60% | 5526 | -35% | -65% | 16% of 5968 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10321 | 10282 | -15% | -31% | 10156 | -29% | -54% | 9752 | -32% | -59% | 18% of 10289 | +9054% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2793 | 2779 | -9% | -11% | 2734 | -36% | -56% | 2601 | -37% | -61% | 23% of 2780 | +33411% |
| pass | 7528 | 7503 | -18% | -35% | 7422 | -26% | -53% | 7151 | -31% | -58% | 17% of 7509 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7130 | 7096 | -19% | -50% | 6983 | -33% | -61% | 6647 | -37% | -65% | 17% of 7100 | +101% |
| yes | 3191 | 3186 | -8% | -1% | 3173 | -19% | -4% | 3105 | -24% | -10% | 21% of 3189 | +28764% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6995 | 6958 | -16% | -45% | 6846 | -31% | -58% | 6524 | -35% | -62% | 19% of 6965 | +100% |
| yes | 3300 | 3298 | -14% | -2% | 3284 | -24% | -9% | 3202 | -28% | -17% | 17% of 3298 | +27797% |
