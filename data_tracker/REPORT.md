# Coin tracker

Updated 2026-12-12 18:25 UTC. Tracking only: no trades, real or paper.

- Coins logged: 9619 (each once, at first sight)
- Scam filter: 7075 pass, 2544 fail

Change = price at 1h / 6h / 24h after first sight vs the price at first sight. Rugged = liquidity under $1,000 at any sample (share of coins at least 1h old). 6h max gain = highest sampled price in the first 6h vs first sight (coins at least 6h old). A coin seen by several sources counts in each.

Filter fails on: mint or freeze authority on, top 10 holders > 30%, dev > 10%, snipers > 20%, bundlers > 20%, Solana Tracker risk >= 10/10. Missing data never fails a coin.

### By source

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| copytop | 1242 | 1238 | -9% | -6% | 1238 | -32% | -27% | 1238 | -38% | -45% | 36% of 1242 | +63% |
| jup_trend | 3175 | 3171 | -14% | -2% | 3143 | -23% | -8% | 3035 | -27% | -14% | 17% of 3171 | +29040% |
| soltracker | 5414 | 5391 | -17% | -50% | 5293 | -30% | -60% | 4984 | -35% | -64% | 15% of 5394 | +108% |

### By on_fomo

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (unknown) | 9619 | 9588 | -15% | -28% | 9462 | -27% | -52% | 9053 | -32% | -58% | 18% of 9595 | +9711% |

### By filter

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fail | 2544 | 2537 | -7% | -7% | 2489 | -35% | -51% | 2386 | -35% | -59% | 23% of 2538 | +36687% |
| pass | 7075 | 7051 | -18% | -34% | 6973 | -25% | -52% | 6667 | -30% | -58% | 16% of 7057 | +79% |

### By graduated (yes) vs bonding (no)

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no | 6526 | 6500 | -18% | -49% | 6396 | -32% | -60% | 6060 | -36% | -65% | 17% of 6504 | +101% |
| yes | 3093 | 3088 | -8% | -1% | 3066 | -18% | -4% | 2993 | -23% | -9% | 21% of 3091 | +29765% |

### By Jupiter trending at first sight

| Group | Coins | 1h n | 1h avg | 1h med | 6h n | 6h avg | 6h med | 24h n | 24h avg | 24h med | Rugged | 6h max gain avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (blank) | 26 | 26 | -36% | -51% | 26 | -33% | -57% | 26 | -19% | -58% | 0% of 26 | +30% |
| no | 6418 | 6391 | -15% | -44% | 6293 | -30% | -57% | 5992 | -34% | -62% | 19% of 6398 | +100% |
| yes | 3175 | 3171 | -14% | -2% | 3143 | -23% | -8% | 3035 | -27% | -14% | 17% of 3171 | +29040% |
