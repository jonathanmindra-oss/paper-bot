# Coin tracker

Updated 2026-12-01 16:55 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2080 (each once, at first sight)
- Scam filter: 1415 pass, 665 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 227 | 218 | -23% | -25% | 186 | -47% | -57% | 93 | -52% | -68% | 30% of 220 | +56% |
| jup_trend | 1181 | 1170 | -5% | -0% | 1087 | -9% | -1% | 777 | -4% | +0% | 5% of 1170 | +83850% |
| soltracker | 729 | 704 | -22% | -46% | 627 | -35% | -59% | 305 | -35% | -61% | 12% of 704 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2080 | 2036 | -12% | -2% | 1859 | -20% | -6% | 1160 | -15% | -5% | 9% of 2038 | +49058% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 665 | 655 | -5% | -0% | 612 | -15% | -1% | 405 | -11% | -1% | 12% of 655 | +148945% |
| pass | 1415 | 1381 | -16% | -4% | 1247 | -23% | -12% | 755 | -17% | -9% | 8% of 1383 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 895 | 863 | -24% | -48% | 766 | -38% | -60% | 364 | -38% | -62% | 14% of 864 | +73% |
| yes | 1185 | 1173 | -3% | -0% | 1093 | -8% | -1% | 796 | -5% | +0% | 6% of 1174 | +83388% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 899 | 866 | -21% | -43% | 772 | -37% | -59% | 383 | -39% | -63% | 16% of 868 | +70% |
| yes | 1181 | 1170 | -5% | -0% | 1087 | -9% | -1% | 777 | -4% | +0% | 5% of 1170 | +83850% |
