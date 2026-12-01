# Coin tracker

Updated 2026-12-01 16:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2045 (each once, at first sight)
- Scam filter: 1389 pass, 656 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 225 | 213 | -23% | -25% | 180 | -47% | -58% | 91 | -52% | -68% | 29% of 215 | +56% |
| jup_trend | 1173 | 1161 | -5% | -0% | 1082 | -9% | -1% | 767 | -3% | +0% | 5% of 1161 | +84237% |
| soltracker | 704 | 684 | -22% | -47% | 613 | -34% | -59% | 292 | -34% | -61% | 12% of 684 | +73% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2045 | 2006 | -12% | -2% | 1836 | -20% | -6% | 1137 | -14% | -5% | 9% of 2008 | +49672% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 656 | 646 | -5% | -0% | 607 | -15% | -1% | 400 | -11% | -1% | 12% of 646 | +150171% |
| pass | 1389 | 1360 | -15% | -4% | 1229 | -23% | -11% | 737 | -16% | -9% | 8% of 1362 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 869 | 841 | -24% | -49% | 749 | -38% | -60% | 351 | -37% | -62% | 14% of 842 | +73% |
| yes | 1176 | 1165 | -3% | -0% | 1087 | -8% | -1% | 786 | -4% | +0% | 6% of 1166 | +83848% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 872 | 845 | -22% | -44% | 754 | -36% | -59% | 370 | -38% | -62% | 16% of 847 | +70% |
| yes | 1173 | 1161 | -5% | -0% | 1082 | -9% | -1% | 767 | -3% | +0% | 5% of 1161 | +84237% |
