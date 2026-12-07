# Coin tracker

Updated 2026-12-07 02:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6344 (each once, at first sight)
- Scam filter: 4588 pass, 1756 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1137 | 1131 | -9% | -10% | 1112 | -34% | -36% | 972 | -39% | -49% | 35% of 1135 | +69% |
| jup_trend | 2374 | 2368 | -10% | -1% | 2319 | -15% | -3% | 2234 | -20% | -6% | 12% of 2368 | +39333% |
| soltracker | 2996 | 2969 | -15% | -49% | 2865 | -27% | -60% | 2630 | -39% | -64% | 15% of 2972 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6344 | 6305 | -12% | -13% | 6135 | -23% | -41% | 5694 | -31% | -51% | 17% of 6312 | +14927% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1756 | 1747 | -5% | -2% | 1708 | -30% | -24% | 1572 | -31% | -35% | 20% of 1748 | +53398% |
| pass | 4588 | 4558 | -15% | -20% | 4427 | -20% | -44% | 4122 | -31% | -53% | 16% of 4564 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3821 | 3792 | -16% | -47% | 3663 | -28% | -59% | 3324 | -40% | -64% | 17% of 3796 | +107% |
| yes | 2523 | 2513 | -7% | -0% | 2472 | -15% | -3% | 2370 | -18% | -6% | 17% of 2516 | +36900% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3956 | 3923 | -14% | -40% | 3802 | -28% | -56% | 3446 | -38% | -61% | 20% of 3930 | +103% |
| yes | 2374 | 2368 | -10% | -1% | 2319 | -15% | -3% | 2234 | -20% | -6% | 12% of 2368 | +39333% |
