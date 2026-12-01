# Coin tracker

Updated 2026-12-01 17:05 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2086 (each once, at first sight)
- Scam filter: 1419 pass, 667 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 227 | 222 | -22% | -24% | 188 | -47% | -58% | 93 | -52% | -68% | 29% of 224 | +55% |
| jup_trend | 1187 | 1172 | -5% | -0% | 1087 | -9% | -1% | 780 | -4% | +0% | 5% of 1172 | +83850% |
| soltracker | 729 | 704 | -22% | -46% | 627 | -35% | -59% | 326 | -34% | -61% | 12% of 704 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2086 | 2041 | -12% | -2% | 1861 | -20% | -6% | 1184 | -15% | -6% | 9% of 2043 | +49005% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 667 | 655 | -5% | -0% | 613 | -15% | -1% | 410 | -11% | -1% | 12% of 655 | +148702% |
| pass | 1419 | 1386 | -15% | -4% | 1248 | -23% | -12% | 774 | -17% | -10% | 8% of 1388 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 896 | 866 | -24% | -47% | 768 | -38% | -61% | 385 | -37% | -63% | 14% of 867 | +73% |
| yes | 1190 | 1175 | -3% | -0% | 1093 | -8% | -1% | 799 | -5% | +0% | 6% of 1176 | +83388% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 899 | 869 | -21% | -43% | 774 | -37% | -59% | 404 | -37% | -63% | 16% of 871 | +70% |
| yes | 1187 | 1172 | -5% | -0% | 1087 | -9% | -1% | 780 | -4% | +0% | 5% of 1172 | +83850% |
