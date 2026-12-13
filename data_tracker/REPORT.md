# Coin tracker

Updated 2026-12-13 01:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9854 (each once, at first sight)
- Scam filter: 7224 pass, 2630 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3228 | 3219 | -15% | -2% | 3184 | -23% | -9% | 3088 | -27% | -15% | 17% of 3219 | +28668% |
| soltracker | 5598 | 5573 | -17% | -50% | 5435 | -30% | -60% | 5128 | -35% | -64% | 15% of 5576 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9854 | 9816 | -15% | -29% | 9644 | -28% | -52% | 9247 | -32% | -58% | 18% of 9823 | +9530% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2630 | 2617 | -8% | -8% | 2549 | -35% | -53% | 2435 | -36% | -60% | 23% of 2618 | +35828% |
| pass | 7224 | 7199 | -18% | -34% | 7095 | -25% | -52% | 6812 | -31% | -58% | 17% of 7205 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6725 | 6698 | -18% | -49% | 6550 | -32% | -60% | 6213 | -36% | -65% | 17% of 6702 | +102% |
| yes | 3129 | 3118 | -8% | -1% | 3094 | -19% | -4% | 3034 | -23% | -9% | 21% of 3121 | +29496% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6600 | 6571 | -15% | -44% | 6434 | -30% | -57% | 6133 | -35% | -62% | 19% of 6578 | +101% |
| yes | 3228 | 3219 | -15% | -2% | 3184 | -23% | -9% | 3088 | -27% | -15% | 17% of 3219 | +28668% |
