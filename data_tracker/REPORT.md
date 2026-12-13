# Coin tracker

Updated 2026-12-13 06:50 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9963 (each once, at first sight)
- Scam filter: 7292 pass, 2671 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3247 | 3245 | -15% | -2% | 3222 | -24% | -9% | 3112 | -27% | -16% | 17% of 3245 | +28330% |
| soltracker | 5689 | 5666 | -17% | -50% | 5574 | -31% | -60% | 5214 | -35% | -64% | 16% of 5669 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9963 | 9934 | -15% | -29% | 9820 | -28% | -53% | 9356 | -32% | -58% | 18% of 9941 | +9361% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2671 | 2659 | -8% | -9% | 2617 | -36% | -54% | 2457 | -36% | -60% | 23% of 2660 | +34899% |
| pass | 7292 | 7275 | -18% | -35% | 7203 | -25% | -53% | 6899 | -30% | -58% | 17% of 7281 | +80% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6818 | 6794 | -19% | -50% | 6699 | -32% | -60% | 6305 | -36% | -65% | 17% of 6798 | +101% |
| yes | 3145 | 3140 | -8% | -1% | 3121 | -19% | -4% | 3051 | -23% | -10% | 21% of 3143 | +29242% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6690 | 6663 | -16% | -45% | 6572 | -30% | -58% | 6218 | -35% | -62% | 19% of 6670 | +100% |
| yes | 3247 | 3245 | -15% | -2% | 3222 | -24% | -9% | 3112 | -27% | -16% | 17% of 3245 | +28330% |
