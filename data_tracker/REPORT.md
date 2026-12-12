# Coin tracker

Updated 2026-12-12 21:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9722 (each once, at first sight)
- Scam filter: 7138 pass, 2584 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3196 | 3187 | -15% | -2% | 3158 | -23% | -8% | 3058 | -27% | -14% | 17% of 3187 | +28903% |
| soltracker | 5497 | 5462 | -17% | -50% | 5344 | -31% | -60% | 5040 | -35% | -64% | 15% of 5465 | +107% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9722 | 9674 | -15% | -28% | 9528 | -28% | -52% | 9130 | -32% | -58% | 18% of 9681 | +9644% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2584 | 2566 | -7% | -7% | 2511 | -35% | -52% | 2401 | -36% | -59% | 23% of 2567 | +36366% |
| pass | 7138 | 7108 | -18% | -34% | 7017 | -25% | -52% | 6729 | -30% | -58% | 17% of 7114 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6617 | 6578 | -18% | -49% | 6450 | -32% | -60% | 6120 | -36% | -65% | 17% of 6582 | +100% |
| yes | 3105 | 3096 | -8% | -1% | 3078 | -19% | -4% | 3010 | -23% | -9% | 21% of 3099 | +29649% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6500 | 6461 | -15% | -44% | 6344 | -30% | -57% | 6046 | -34% | -62% | 19% of 6468 | +99% |
| yes | 3196 | 3187 | -15% | -2% | 3158 | -23% | -8% | 3058 | -27% | -14% | 17% of 3187 | +28903% |
