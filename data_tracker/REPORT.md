# Coin tracker

Updated 2026-12-12 18:10 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9619 (each once, at first sight)
- Scam filter: 7075 pass, 2544 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3175 | 3169 | -14% | -2% | 3142 | -23% | -8% | 3035 | -27% | -14% | 17% of 3169 | +29050% |
| soltracker | 5414 | 5391 | -17% | -50% | 5284 | -30% | -60% | 4972 | -35% | -64% | 15% of 5394 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9619 | 9586 | -15% | -28% | 9452 | -27% | -52% | 9041 | -32% | -58% | 18% of 9593 | +9721% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2544 | 2537 | -7% | -7% | 2487 | -35% | -51% | 2382 | -35% | -59% | 23% of 2538 | +36716% |
| pass | 7075 | 7049 | -18% | -34% | 6965 | -25% | -52% | 6659 | -30% | -58% | 16% of 7055 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6526 | 6498 | -18% | -49% | 6386 | -32% | -60% | 6048 | -36% | -65% | 17% of 6502 | +101% |
| yes | 3093 | 3088 | -8% | -1% | 3066 | -18% | -4% | 2993 | -23% | -9% | 21% of 3091 | +29765% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6418 | 6391 | -15% | -44% | 6284 | -30% | -57% | 5980 | -34% | -62% | 19% of 6398 | +100% |
| yes | 3175 | 3169 | -14% | -2% | 3142 | -23% | -8% | 3035 | -27% | -14% | 17% of 3169 | +29050% |
