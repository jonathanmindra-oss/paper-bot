# Coin tracker

Updated 2026-12-01 17:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2088 (each once, at first sight)
- Scam filter: 1420 pass, 668 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 227 | 223 | -22% | -24% | 188 | -47% | -58% | 93 | -52% | -68% | 29% of 225 | +55% |
| jup_trend | 1189 | 1173 | -5% | -0% | 1087 | -9% | -1% | 781 | -4% | +0% | 5% of 1173 | +83850% |
| soltracker | 729 | 704 | -22% | -46% | 627 | -35% | -59% | 326 | -34% | -61% | 12% of 704 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2088 | 2043 | -12% | -2% | 1861 | -20% | -6% | 1185 | -15% | -6% | 9% of 2045 | +49005% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 668 | 656 | -5% | -0% | 613 | -15% | -1% | 411 | -11% | -1% | 12% of 656 | +148702% |
| pass | 1420 | 1387 | -16% | -4% | 1248 | -23% | -12% | 774 | -17% | -10% | 8% of 1389 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 896 | 868 | -24% | -47% | 768 | -38% | -61% | 385 | -37% | -63% | 14% of 869 | +73% |
| yes | 1192 | 1175 | -3% | -0% | 1093 | -8% | -1% | 800 | -5% | +0% | 6% of 1176 | +83388% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 899 | 870 | -21% | -43% | 774 | -37% | -59% | 404 | -37% | -63% | 16% of 872 | +70% |
| yes | 1189 | 1173 | -5% | -0% | 1087 | -9% | -1% | 781 | -4% | +0% | 5% of 1173 | +83850% |
