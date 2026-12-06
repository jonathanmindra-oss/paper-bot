# Coin tracker

Updated 2026-12-06 22:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6211 (each once, at first sight)
- Scam filter: 4482 pass, 1729 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1124 | 1116 | -9% | -10% | 1084 | -34% | -36% | 943 | -39% | -47% | 35% of 1120 | +68% |
| jup_trend | 2336 | 2329 | -10% | -1% | 2289 | -15% | -3% | 2211 | -20% | -6% | 12% of 2329 | +39848% |
| soltracker | 2914 | 2895 | -15% | -49% | 2808 | -27% | -60% | 2563 | -38% | -64% | 15% of 2898 | +118% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6211 | 6177 | -12% | -12% | 6029 | -22% | -40% | 5578 | -30% | -51% | 17% of 6184 | +15188% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1729 | 1723 | -6% | -2% | 1678 | -30% | -23% | 1536 | -30% | -33% | 19% of 1724 | +54351% |
| pass | 4482 | 4454 | -15% | -19% | 4351 | -20% | -44% | 4042 | -30% | -53% | 16% of 4460 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3720 | 3696 | -16% | -47% | 3584 | -28% | -59% | 3238 | -39% | -64% | 17% of 3700 | +107% |
| yes | 2491 | 2481 | -7% | -0% | 2445 | -14% | -3% | 2340 | -18% | -6% | 17% of 2484 | +37306% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3861 | 3834 | -14% | -40% | 3726 | -27% | -56% | 3353 | -37% | -61% | 20% of 3841 | +104% |
| yes | 2336 | 2329 | -10% | -1% | 2289 | -15% | -3% | 2211 | -20% | -6% | 12% of 2329 | +39848% |
