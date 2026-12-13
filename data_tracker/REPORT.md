# Coin tracker

Updated 2026-12-13 11:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 10041 (each once, at first sight)
- Scam filter: 7342 pass, 2699 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3266 | 3263 | -15% | -2% | 3244 | -24% | -9% | 3139 | -27% | -16% | 17% of 3263 | +28139% |
| soltracker | 5748 | 5739 | -17% | -50% | 5660 | -31% | -60% | 5278 | -35% | -65% | 15% of 5742 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 10041 | 10025 | -16% | -30% | 9927 | -28% | -53% | 9443 | -32% | -59% | 18% of 10032 | +9261% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2699 | 2693 | -8% | -9% | 2657 | -36% | -54% | 2484 | -36% | -60% | 23% of 2694 | +34375% |
| pass | 7342 | 7332 | -18% | -35% | 7270 | -25% | -53% | 6959 | -31% | -58% | 17% of 7338 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6878 | 6868 | -19% | -50% | 6788 | -32% | -61% | 6377 | -37% | -65% | 17% of 6872 | +101% |
| yes | 3163 | 3157 | -8% | -1% | 3139 | -19% | -4% | 3066 | -23% | -10% | 21% of 3160 | +29075% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6749 | 6736 | -16% | -45% | 6657 | -30% | -58% | 6278 | -35% | -62% | 19% of 6743 | +100% |
| yes | 3266 | 3263 | -15% | -2% | 3244 | -24% | -9% | 3139 | -27% | -16% | 17% of 3263 | +28139% |
