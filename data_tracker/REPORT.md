# Coin tracker

Updated 2026-12-20 09:45 UTC. Tracking only: no trades, real or paper.

- Coins logged: 14150 (each once, at first sight)
- Scam filter: 9982 pass, 4168 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 4038 | 4034 | -16% | -4% | 4020 | -28% | -17% | 3937 | -32% | -28% | 20% of 4034 | +22722% |
| soltracker | 9122 | 9098 | -19% | -51% | 9035 | -30% | -60% | 8650 | -35% | -64% | 16% of 9105 | +109% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 14150 | 14118 | -17% | -39% | 14041 | -29% | -56% | 13578 | -34% | -61% | 18% of 14129 | +6578% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 4168 | 4157 | -12% | -30% | 4124 | -37% | -60% | 3955 | -41% | -65% | 23% of 4161 | +22184% |
| pass | 9982 | 9961 | -19% | -41% | 9917 | -26% | -55% | 9623 | -31% | -60% | 16% of 9968 | +86% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 10438 | 10413 | -20% | -51% | 10348 | -32% | -61% | 9936 | -36% | -65% | 17% of 10421 | +104% |
| yes | 3712 | 3705 | -10% | -1% | 3693 | -22% | -6% | 3642 | -27% | -14% | 22% of 3708 | +24725% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 10086 | 10058 | -17% | -48% | 9995 | -30% | -59% | 9615 | -35% | -63% | 18% of 10069 | +104% |
| yes | 4038 | 4034 | -16% | -4% | 4020 | -28% | -17% | 3937 | -32% | -28% | 20% of 4034 | +22722% |
