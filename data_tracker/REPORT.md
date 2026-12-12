# Coin tracker

Updated 2026-12-12 22:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9743 (each once, at first sight)
- Scam filter: 7148 pass, 2595 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3198 | 3192 | -15% | -2% | 3163 | -23% | -8% | 3061 | -27% | -14% | 17% of 3192 | +28858% |
| soltracker | 5516 | 5479 | -17% | -50% | 5369 | -31% | -60% | 5050 | -35% | -64% | 15% of 5482 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9743 | 9696 | -15% | -28% | 9558 | -28% | -52% | 9143 | -32% | -58% | 18% of 9703 | +9615% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2595 | 2577 | -8% | -7% | 2528 | -35% | -52% | 2404 | -36% | -59% | 23% of 2578 | +36125% |
| pass | 7148 | 7119 | -18% | -34% | 7030 | -25% | -52% | 6739 | -30% | -58% | 17% of 7125 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6637 | 6596 | -18% | -49% | 6475 | -32% | -60% | 6130 | -36% | -65% | 17% of 6600 | +101% |
| yes | 3106 | 3100 | -8% | -1% | 3083 | -19% | -4% | 3013 | -23% | -9% | 21% of 3103 | +29601% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6519 | 6478 | -15% | -44% | 6369 | -30% | -57% | 6056 | -34% | -62% | 19% of 6485 | +100% |
| yes | 3198 | 3192 | -15% | -2% | 3163 | -23% | -8% | 3061 | -27% | -14% | 17% of 3192 | +28858% |
