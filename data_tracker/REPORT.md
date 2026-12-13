# Coin tracker

Updated 2026-12-13 21:15 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10289 (each once, at first sight)
- Scam filter: 7509 pass, 2780 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3298 | 3295 | -15% | -2% | 3276 | -24% | -9% | 3194 | -28% | -17% | 17% of 3295 | +27865% |
| soltracker | 5968 | 5943 | -17% | -51% | 5813 | -32% | -60% | 5480 | -35% | -65% | 16% of 5946 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10289 | 10257 | -15% | -31% | 10111 | -28% | -53% | 9699 | -32% | -59% | 18% of 10264 | +9094% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2780 | 2774 | -9% | -11% | 2719 | -36% | -55% | 2577 | -37% | -61% | 23% of 2775 | +33594% |
| pass | 7509 | 7483 | -18% | -35% | 7392 | -26% | -53% | 7122 | -31% | -58% | 17% of 7489 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 7100 | 7074 | -19% | -50% | 6942 | -33% | -61% | 6598 | -36% | -65% | 17% of 7078 | +101% |
| yes | 3189 | 3183 | -8% | -1% | 3169 | -19% | -4% | 3101 | -24% | -10% | 21% of 3186 | +28800% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6965 | 6936 | -16% | -45% | 6809 | -31% | -58% | 6479 | -35% | -62% | 19% of 6943 | +100% |
| yes | 3298 | 3295 | -15% | -2% | 3276 | -24% | -9% | 3194 | -28% | -17% | 17% of 3295 | +27865% |
