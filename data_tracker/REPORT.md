# Coin tracker

Updated 2026-12-06 22:30 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6214 (each once, at first sight)
- Scam filter: 4485 pass, 1729 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1124 | 1117 | -9% | -10% | 1087 | -34% | -36% | 944 | -39% | -47% | 35% of 1121 | +69% |
| jup_trend | 2339 | 2330 | -10% | -1% | 2291 | -15% | -3% | 2212 | -20% | -6% | 12% of 2330 | +39813% |
| soltracker | 2914 | 2895 | -15% | -49% | 2815 | -27% | -60% | 2563 | -38% | -64% | 15% of 2898 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6214 | 6179 | -13% | -12% | 6039 | -22% | -40% | 5580 | -30% | -51% | 17% of 6186 | +15163% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1729 | 1723 | -6% | -2% | 1681 | -30% | -23% | 1537 | -30% | -33% | 19% of 1724 | +54255% |
| pass | 4485 | 4456 | -15% | -19% | 4358 | -20% | -44% | 4043 | -30% | -53% | 16% of 4462 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3723 | 3697 | -16% | -47% | 3593 | -28% | -59% | 3238 | -39% | -64% | 17% of 3701 | +108% |
| yes | 2491 | 2482 | -7% | -0% | 2446 | -14% | -3% | 2342 | -18% | -6% | 17% of 2485 | +37291% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3861 | 3835 | -14% | -40% | 3734 | -27% | -56% | 3354 | -37% | -61% | 20% of 3842 | +104% |
| yes | 2339 | 2330 | -10% | -1% | 2291 | -15% | -3% | 2212 | -20% | -6% | 12% of 2330 | +39813% |
