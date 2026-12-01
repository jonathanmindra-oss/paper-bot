# Coin tracker

Updated 2026-12-01 17:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 2095 (each once, at first sight)
- Scam filter: 1425 pass, 670 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 229 | 224 | -22% | -24% | 189 | -47% | -57% | 94 | -52% | -68% | 30% of 226 | +55% |
| jup_trend | 1194 | 1173 | -5% | -0% | 1088 | -9% | -1% | 784 | -4% | +0% | 5% of 1173 | +83772% |
| soltracker | 729 | 715 | -22% | -47% | 627 | -35% | -59% | 326 | -34% | -61% | 12% of 715 | +74% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 2095 | 2055 | -12% | -2% | 1863 | -20% | -6% | 1189 | -15% | -6% | 9% of 2057 | +48953% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 670 | 660 | -5% | -0% | 615 | -15% | -1% | 412 | -11% | -1% | 12% of 660 | +148218% |
| pass | 1425 | 1395 | -16% | -4% | 1248 | -23% | -12% | 777 | -17% | -11% | 8% of 1397 | +36% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 899 | 879 | -24% | -48% | 768 | -38% | -61% | 387 | -37% | -63% | 14% of 880 | +73% |
| yes | 1196 | 1176 | -3% | -0% | 1095 | -8% | -1% | 802 | -5% | +0% | 6% of 1177 | +83236% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 901 | 882 | -21% | -44% | 775 | -37% | -59% | 405 | -37% | -63% | 16% of 884 | +70% |
| yes | 1194 | 1173 | -5% | -0% | 1088 | -9% | -1% | 784 | -4% | +0% | 5% of 1173 | +83772% |
