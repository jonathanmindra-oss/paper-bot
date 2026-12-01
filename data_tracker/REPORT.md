# Coin tracker

Updated 2026-12-01 16:35 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2058 (each once, at first sight)
- Scam filter: 1398 pass, 660 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 226 | 215 | -23% | -25% | 181 | -47% | -57% | 92 | -52% | -68% | 29% of 217 | +56% |
| jup_trend | 1174 | 1164 | -5% | -0% | 1083 | -9% | -1% | 771 | -3% | +0% | 5% of 1164 | +84159% |
| soltracker | 715 | 695 | -22% | -47% | 622 | -35% | -59% | 305 | -35% | -61% | 12% of 695 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2058 | 2021 | -12% | -2% | 1846 | -20% | -6% | 1154 | -15% | -5% | 9% of 2023 | +49403% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 660 | 651 | -5% | -0% | 609 | -15% | -1% | 403 | -11% | -1% | 12% of 651 | +149678% |
| pass | 1398 | 1370 | -16% | -4% | 1237 | -23% | -11% | 751 | -17% | -9% | 8% of 1372 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 881 | 853 | -24% | -49% | 758 | -38% | -60% | 364 | -38% | -62% | 14% of 854 | +73% |
| yes | 1177 | 1168 | -3% | -0% | 1088 | -8% | -1% | 790 | -4% | +0% | 6% of 1169 | +83771% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 884 | 857 | -22% | -44% | 763 | -36% | -59% | 383 | -39% | -63% | 16% of 859 | +71% |
| yes | 1174 | 1164 | -5% | -0% | 1083 | -9% | -1% | 771 | -3% | +0% | 5% of 1164 | +84159% |
