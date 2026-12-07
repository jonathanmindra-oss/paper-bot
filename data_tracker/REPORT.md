# Coin tracker

Updated 2026-12-07 03:20 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6379 (each once, at first sight)
- Scam filter: 4617 pass, 1762 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1145 | 1133 | -9% | -9% | 1116 | -34% | -36% | 986 | -39% | -49% | 35% of 1137 | +68% |
| jup_trend | 2380 | 2374 | -10% | -1% | 2329 | -15% | -3% | 2240 | -20% | -6% | 12% of 2374 | +39164% |
| soltracker | 3017 | 2993 | -15% | -49% | 2896 | -27% | -60% | 2647 | -39% | -64% | 15% of 2996 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6379 | 6337 | -13% | -13% | 6178 | -23% | -41% | 5730 | -31% | -51% | 17% of 6344 | +14824% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1762 | 1755 | -5% | -2% | 1723 | -30% | -24% | 1586 | -31% | -36% | 20% of 1756 | +52935% |
| pass | 4617 | 4582 | -15% | -20% | 4455 | -20% | -45% | 4144 | -31% | -53% | 16% of 4588 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3848 | 3817 | -16% | -47% | 3697 | -28% | -59% | 3349 | -40% | -64% | 17% of 3821 | +107% |
| yes | 2531 | 2520 | -7% | -0% | 2481 | -15% | -3% | 2381 | -18% | -6% | 17% of 2523 | +36766% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3985 | 3949 | -14% | -40% | 3835 | -28% | -56% | 3476 | -38% | -61% | 20% of 3956 | +104% |
| yes | 2380 | 2374 | -10% | -1% | 2329 | -15% | -3% | 2240 | -20% | -6% | 12% of 2374 | +39164% |
