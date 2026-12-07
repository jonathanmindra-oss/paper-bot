# Coin tracker

Updated 2026-12-07 01:00 UTC. Tracking only: no trades, real or paper.

- Coins logged: 6296 (each once, at first sight)
- Scam filter: 4553 pass, 1743 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1134 | 1128 | -9% | -10% | 1107 | -34% | -36% | 962 | -39% | -47% | 35% of 1132 | +69% |
| jup_trend | 2367 | 2353 | -10% | -1% | 2310 | -15% | -3% | 2229 | -20% | -6% | 12% of 2353 | +39486% |
| soltracker | 2958 | 2939 | -15% | -49% | 2848 | -27% | -60% | 2615 | -39% | -64% | 15% of 2942 | +117% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 6296 | 6257 | -12% | -12% | 6107 | -23% | -40% | 5664 | -31% | -51% | 17% of 6264 | +14995% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 1743 | 1736 | -5% | -2% | 1698 | -30% | -23% | 1558 | -30% | -35% | 20% of 1737 | +53712% |
| pass | 4553 | 4521 | -15% | -20% | 4409 | -20% | -44% | 4106 | -31% | -53% | 16% of 4527 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 3782 | 3758 | -16% | -47% | 3643 | -28% | -59% | 3302 | -40% | -64% | 17% of 3762 | +107% |
| yes | 2514 | 2499 | -7% | -0% | 2464 | -15% | -3% | 2362 | -18% | -6% | 17% of 2502 | +37019% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 14 | 14 | -26% | -51% | 14 | -27% | -58% | 14 | +2% | -59% | 0% of 14 | +33% |
| no | 3915 | 3890 | -14% | -40% | 3783 | -27% | -56% | 3421 | -38% | -61% | 20% of 3897 | +104% |
| yes | 2367 | 2353 | -10% | -1% | 2310 | -15% | -3% | 2229 | -20% | -6% | 12% of 2353 | +39486% |
