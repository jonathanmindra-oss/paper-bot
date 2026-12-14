# Coin tracker

Updated 2026-12-14 03:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10452 (each once, at first sight)
- Scam filter: 7604 pass, 2848 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3315 | 3314 | -14% | -2% | 3298 | -24% | -9% | 3237 | -28% | -17% | 17% of 3314 | +27679% |
| soltracker | 6114 | 6096 | -18% | -51% | 5966 | -32% | -60% | 5631 | -36% | -65% | 16% of 6099 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10452 | 10429 | -16% | -31% | 10283 | -29% | -54% | 9891 | -33% | -59% | 18% of 10436 | +8944% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2848 | 2839 | -9% | -12% | 2779 | -36% | -56% | 2647 | -37% | -62% | 23% of 2840 | +32872% |
| pass | 7604 | 7590 | -18% | -36% | 7504 | -26% | -53% | 7244 | -31% | -59% | 16% of 7596 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7247 | 7228 | -19% | -51% | 7097 | -33% | -61% | 6757 | -37% | -65% | 17% of 7232 | +101% |
| yes | 3205 | 3201 | -8% | -1% | 3186 | -19% | -4% | 3134 | -24% | -10% | 21% of 3204 | +28647% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 7111 | 7089 | -16% | -46% | 6959 | -31% | -58% | 6628 | -35% | -63% | 19% of 7096 | +100% |
| yes | 3315 | 3314 | -14% | -2% | 3298 | -24% | -9% | 3237 | -28% | -17% | 17% of 3314 | +27679% |
