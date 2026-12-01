# Coin tracker

Updated 2026-12-01 16:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2043 (each once, at first sight)
- Scam filter: 1388 pass, 655 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 224 | 211 | -23% | -28% | 180 | -47% | -58% | 91 | -52% | -68% | 30% of 213 | +56% |
| jup_trend | 1172 | 1158 | -5% | -0% | 1080 | -8% | -1% | 761 | -3% | +0% | 5% of 1158 | +84393% |
| soltracker | 704 | 684 | -22% | -47% | 613 | -34% | -59% | 292 | -34% | -61% | 12% of 684 | +73% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2043 | 2001 | -12% | -2% | 1834 | -20% | -6% | 1131 | -15% | -5% | 9% of 2003 | +49726% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 655 | 645 | -5% | -0% | 607 | -15% | -1% | 398 | -11% | -1% | 12% of 645 | +150171% |
| pass | 1388 | 1356 | -15% | -4% | 1227 | -22% | -11% | 733 | -16% | -9% | 8% of 1358 | +35% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 867 | 841 | -24% | -49% | 748 | -38% | -60% | 350 | -37% | -62% | 14% of 842 | +73% |
| yes | 1176 | 1160 | -3% | -0% | 1086 | -7% | -1% | 781 | -4% | +0% | 6% of 1161 | +83925% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 871 | 843 | -22% | -44% | 754 | -36% | -59% | 370 | -38% | -62% | 16% of 845 | +70% |
| yes | 1172 | 1158 | -5% | -0% | 1080 | -8% | -1% | 761 | -3% | +0% | 5% of 1158 | +84393% |
